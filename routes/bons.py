"""Private Bonablage. OCR-Ergebnisse bleiben bis zur Prüfung unbestätigt."""
from datetime import datetime, timezone
from pathlib import Path
from hashlib import sha256
from uuid import uuid4
from flask import Blueprint, request, render_template, redirect, url_for, current_app, abort
from flask_login import login_required
from extensions import db
from models import Kassenbon, KassenbonPosition
from services.bon_parser import analyse
from routes.stammdaten import _benutzer_id, _query, _fehler, FEHLER
from services.haushalt_service import aktive_haushalte, haushaltszugriff_erfordern
from services.bon_ocr import lesen

bp = Blueprint('bons', __name__, url_prefix='/bons')
LIMIT = 10 * 1024**2


def ablauf(now):
    try:
        return now.replace(year=now.year + 1)
    except ValueError:
        return now.replace(year=now.year + 1, day=28)


@bp.route('/', methods=['GET', 'POST'])
@login_required
def liste():
    uid = _benutzer_id()
    try:
        if not request.args and request.method == 'GET':
            choices = aktive_haushalte(uid)
            if len(choices) == 1:
                return redirect(url_for('bons.liste', haushalt_id=choices[0].haushalt_id))
            return render_template('bons.html', auswahl=choices)
        hid = _query()
        h = haushaltszugriff_erfordern(uid, hid)
        rows = Kassenbon.query.filter_by(haushalt_id=hid, datei_geloescht_am=None).filter(
            Kassenbon.dateipfad.isnot(None), Kassenbon.loeschen_am > datetime.now(timezone.utc))

        def show(error='', code=200):
            return render_template('bons.html', analyse=analyse, haushalt=h, fehler=error,
                                   bons=rows.order_by(Kassenbon.id.desc()).limit(10).all()), code

        if request.method == 'GET':
            return show()
        files = list(request.files.items(multi=True))
        if len(files) != 1 or files[0][0] != 'bon':
            return show('Bitte genau einen Bon auswählen.', 400)
        f = files[0][1]
        ext = Path(f.filename or '').suffix.lower()
        data = f.stream.read(LIMIT + 1)
        if len(data) > LIMIT:
            return show('Die Datei ist größer als 10 MiB.', 413)
        digest = sha256(data).hexdigest()
        if rows.filter_by(datei_hash=digest).first():
            return show('Diese Datei ist im Haushalt schon gespeichert.', 409)
        try:
            text = '\n\n'.join(lesen(data, 'bon' + ext))
        except Exception:
            return show('Datei nicht lesbar. Bitte Format, Bildqualität und OCR prüfen.', 422)
        if not text.strip() or len(text) > 100000:
            return show('Text fehlt oder ist zu lang.', 422)
        db.session.expire_all()
        haushaltszugriff_erfordern(uid, hid)
        now = datetime.now(timezone.utc)
        rel = Path('bons') / str(hid) / (uuid4().hex + ext)
        root = Path(current_app.instance_path).resolve()
        target = root / rel
        if target.resolve() != target:
            abort(503)
        created = False
        try:
            target.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
            with target.open('xb') as stream:
                created = True
                stream.write(data)
            v = analyse(text)
            bon = Kassenbon(einkaufsdatum=v["date"], gesamtbetrag=v["total"],
                haushalt_id=hid, hochgeladen_von_id=uid,
                original_dateiname=(f.filename or '').replace('\\','/').split('/')[-1][:255],
                dateipfad=rel.as_posix(), dateityp=ext[1:], dateigroesse=len(data),
                datei_hash=digest, ocr_text=text, ocr_status='verarbeitet',
                hochgeladen_am=now, loeschen_am=ablauf(now), bestaetigt=False)
            bon.positionen = [KassenbonPosition(**row) for row in v['rows']]
            db.session.add(bon)
            db.session.commit()
        except Exception:
            db.session.rollback()
            if created:
                target.unlink(missing_ok=True)
            return show('Speicherung fehlgeschlagen.', 503)
        return redirect(url_for('bons.liste', haushalt_id=hid), code=303)
    except FEHLER as exc:
        _fehler(exc)

from services.bon_abgleich import register
register(bp)

from services.bon_archiv import register as archiv_registrieren
archiv_registrieren(bp)
