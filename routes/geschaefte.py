from flask import Blueprint, request, render_template, redirect, url_for, abort, flash
from flask_login import login_required
from routes.stammdaten import _benutzer_id, _query, _ident, _form, _fehler, FEHLER
from services.haushalt_service import aktive_haushalte, haushaltszugriff_erfordern
from services.geschaefte import verwalten, felder, Fehler, Konflikt

bp = Blueprint('geschaefte', __name__, url_prefix='/geschaefte')


@bp.get('/')
@login_required
def liste():
    uid = _benutzer_id()
    try:
        if not request.args:
            auswahl = aktive_haushalte(uid)
            if len(auswahl) == 1:
                return redirect(url_for('geschaefte.liste', haushalt_id=auswahl[0].haushalt_id))
            return render_template('geschaefte.html', auswahl=auswahl)
        hid = _query(('q','sicht'))
        q, sicht = request.args.get('q',''), request.args.get('sicht','aktiv')
        h = haushaltszugriff_erfordern(uid, hid)
        return render_template('geschaefte.html', haushalt=h, q=q, sicht=sicht,
                               shops=verwalten(uid,hid,suche=q,sicht=sicht))
    except FEHLER as exc:
        _fehler(exc)


@bp.route('/neu', methods=['GET','POST'])
@bp.route('/<ident>/<aktion>', methods=['GET','POST'])
@login_required
def formular(ident=None, aktion='neu'):
    if ident is not None:
        ident = _ident(ident)
        if aktion not in ('bearbeiten','aktivieren','deaktivieren','loeschen'):
            abort(404)
    if request.method == 'GET' and aktion in ('aktivieren','deaktivieren'):
        abort(405)
    try:
        uid, hid = _benutzer_id(), _query()
        h = haushaltszugriff_erfordern(uid,hid)
        d = verwalten(uid,hid,aktion,ident)
        error, code = '', 200
        if request.method == 'POST':
            keys = set(felder) if aktion in ('neu','bearbeiten') else set()
            if aktion == 'loeschen':
                keys.add('bestaetigt')
            f = _form(keys | {'version'})
            try:
                verwalten(uid,hid,aktion,ident,f)
            except (Fehler, Konflikt) as exc:
                error, code = str(exc), 409 if isinstance(exc,Konflikt) else 400
                d.update({k:f[k][:n] for k,n in felder.items() if k in f})
                d['version'] = f['version'][:64]
            else:
                flash('Änderung gespeichert.', 'success')
                return redirect(url_for('geschaefte.liste',haushalt_id=hid,sicht='alle'),303)
        return render_template('geschaeft_formular.html', haushalt=h, d=d, felder=felder,
                               aktion=aktion, fehler=error), code
    except FEHLER as exc:
        _fehler(exc)
