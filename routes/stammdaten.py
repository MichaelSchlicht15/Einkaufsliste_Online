"""Geschützte HTTP-Schnittstellen für Phase 6.5.6."""
from flask import Blueprint, abort, flash, redirect, render_template, request, url_for, current_app
from flask_login import login_required
from sqlalchemy.exc import SQLAlchemyError
from routes.haushalte import _benutzer_id
from services.haushalt_service import HaushaltsBerechtigungsfehler, haushaltszugriff_erfordern
from services.einkaufslisten_service import (EinkaufslistenValidierungsfehler, EinkaufslistenKonflikt,
                                             EinkaufslistenNichtGefunden, EinkaufslistenDatenbankfehler)
from services import stammdaten_service as svc

stammdaten_bp = Blueprint('stammdaten', __name__, url_prefix='/artikel')
FEHLER = (HaushaltsBerechtigungsfehler, EinkaufslistenNichtGefunden, EinkaufslistenValidierungsfehler,
          EinkaufslistenKonflikt, EinkaufslistenDatenbankfehler, SQLAlchemyError)


def _fehler(exc):
    if isinstance(exc, HaushaltsBerechtigungsfehler): abort(403)
    if isinstance(exc, EinkaufslistenNichtGefunden): abort(404)
    if isinstance(exc, EinkaufslistenValidierungsfehler): abort(400, description=str(exc))
    if isinstance(exc, EinkaufslistenKonflikt): abort(409, description=str(exc))
    current_app.logger.error('Stammdaten-Anfrage fehlgeschlagen.')
    abort(503)


def _query(extra=()):
    erlaubt = {'haushalt_id', *extra}
    if not set(request.args).issubset(erlaubt) or any(len(request.args.getlist(k)) != 1 for k in request.args):
        abort(400)
    return svc._id(request.args.get('haushalt_id'))


def _ident(wert):
    try: return svc._id(wert)
    except EinkaufslistenValidierungsfehler: abort(404)


def _art(art):
    if art not in svc.FELDER: abort(404)
    return art


def _form(felder):
    if request.mimetype not in ('application/x-www-form-urlencoded', 'multipart/form-data'): abort(415)
    if request.files or set(request.form) != set(felder) | {'csrf_token'}: abort(400)
    if any(len(request.form.getlist(k)) != 1 for k in request.form): abort(400)
    return {k: request.form[k] for k in felder}


@stammdaten_bp.get('/')
@login_required
def uebersicht():
    if not request.args: return redirect(url_for('haushalte.uebersicht'))
    uid = _benutzer_id()
    try:
        hid = _query(('q', 'kategorie_id', 'sicht'))
        haushalt = haushaltszugriff_erfordern(uid, hid)
        q = request.args.get('q', '')
        kat = svc._id(request.args['kategorie_id']) if request.args.get('kategorie_id') else None
        sicht = request.args.get('sicht', 'aktiv')
        daten = svc.katalog(uid, hid, q, kat, sicht)
    except FEHLER as exc: _fehler(exc)
    return render_template('stammdaten.html', haushalt=haushalt, daten=daten, q=q, kat=kat, sicht=sicht)


def _bearbeiten(art, ident=None):
    art = _art(art)
    uid = _benutzer_id()
    try:
        hid = _query()
        haushalt = haushaltszugriff_erfordern(uid, hid)
        daten, kats = svc.formular_daten(uid, hid, art, ident)
        fehler = None
        if request.method == 'POST':
            f = _form(set(svc.FELDER[art]) | {'version'})
            try:
                svc.speichern(uid, hid, art, ident, f['version'], {k: f[k] for k in svc.FELDER[art]})
            except EinkaufslistenValidierungsfehler as exc:
                fehler = str(exc)
                daten.update({k: f[k][:n] for k, n in svc.FELDER[art].items()})
                # Formularversion nicht automatisch aktualisieren.
                daten['version'] = f['version'][:64]
                try: daten['kategorie_id'] = svc._id(daten.get('kategorie_id')) if daten.get('kategorie_id') else None
                except EinkaufslistenValidierungsfehler: daten['kategorie_id'] = None
            else:
                flash('Stammdaten gespeichert.', 'success')
                return redirect(url_for('stammdaten.uebersicht', haushalt_id=hid), code=303)
    except FEHLER as exc: _fehler(exc)
    return render_template('stammdaten_formular.html', haushalt=haushalt, art=art,
                           ident=ident, daten=daten, kategorien=kats, fehler=fehler), 400 if fehler else 200


@stammdaten_bp.route('/<art>/neu', methods=['GET', 'POST'])
@login_required
def neu(art): return _bearbeiten(art)


@stammdaten_bp.route('/<art>/<ident>/bearbeiten', methods=['GET', 'POST'])
@login_required
def bearbeiten(art, ident): return _bearbeiten(art, _ident(ident))


@stammdaten_bp.post('/<art>/<ident>/<aktion>')
@login_required
def status(art, ident, aktion):
    _art(art)
    if aktion not in ('deaktivieren', 'reaktivieren'): abort(404)
    try:
        hid = _query()
        f = _form({'version'})
        svc.aktivitaet(_benutzer_id(), hid, art, _ident(ident), f['version'], aktion == 'reaktivieren')
    except FEHLER as exc: _fehler(exc)
    flash('Status gespeichert.', 'success')
    return redirect(url_for('stammdaten.uebersicht', haushalt_id=hid, sicht='alle'), code=303)


@stammdaten_bp.route('/liste/<liste_id>/hinzufuegen', methods=['GET', 'POST'])
@login_required
def hinzufuegen(liste_id):
    uid = _benutzer_id(); ident = _ident(liste_id)
    try:
        hid = _query()
        if request.method == 'POST':
            felder = {'version', 'artikel_id'}
            # Abwärtskompatibilität für bisherige Formulare (Menge 1, Standardeinheit).
            if 'menge' in request.form or 'einheit' in request.form:
                felder |= {'menge', 'einheit'}
            f = _form(felder)
            svc.hinzufuegen(uid, hid, ident, svc._id(f['artikel_id']), f['version'], f.get('menge', '1'), f.get('einheit', ''))
            flash('Artikel zur Einkaufsliste hinzugefügt.', 'success')
            return redirect(url_for('einkaufslisten.detail', einkaufsliste_id=ident, haushalt_id=hid), code=303)
        v, artikel = svc.auswahl(uid, hid, ident)
        haushalt = haushaltszugriff_erfordern(uid, hid)
    except FEHLER as exc: _fehler(exc)
    return render_template('artikel_hinzufuegen.html', haushalt=haushalt, verwaltung=v, artikel=artikel, einheiten=svc.EINHEITEN)


@stammdaten_bp.route('/liste/<liste_id>/position/<position_id>/<aktion>', methods=['GET', 'POST'])
@login_required
def position(liste_id, position_id, aktion):
    if aktion not in ('bearbeiten', 'entfernen'): abort(404)
    uid = _benutzer_id(); lid = _ident(liste_id); pid = _ident(position_id)
    try:
        hid = _query()
        if request.method == 'POST':
            if aktion == 'bearbeiten':
                f = _form({'version', 'menge', 'einheit'})
                svc.position_aendern(uid, hid, lid, pid, f['version'], aktion, f['menge'], f['einheit'])
            else:
                f = _form({'version', 'bestaetigung'})
                svc.position_aendern(uid, hid, lid, pid, f['version'], aktion, bestaetigt=f['bestaetigung'] == 'ja')
            flash('Einkaufsposition gespeichert.' if aktion == 'bearbeiten' else 'Einkaufsposition entfernt.', 'success')
            return redirect(url_for('einkaufslisten.detail', einkaufsliste_id=lid, haushalt_id=hid), code=303)
        v, p = svc.positionsformular(uid, hid, lid, pid)
        haushalt = haushaltszugriff_erfordern(uid, hid)
    except FEHLER as exc: _fehler(exc)
    return render_template('position_verwalten.html', haushalt=haushalt, verwaltung=v,
                           position=p, aktion=aktion, einheiten=svc.EINHEITEN)


@stammdaten_bp.route('/liste/<liste_id>/position/<position_id>/einkauf', methods=['GET', 'POST'])
@login_required
def einkauf(liste_id, position_id):
    uid = _benutzer_id(); lid = _ident(liste_id); pid = _ident(position_id)
    try:
        hid = _query()
        if request.method == 'POST':
            if request.form.get('aktion') == 'abhaken':
                f = _form({'version', 'aktion'})
                svc.einkaufsstatus_speichern(uid, hid, lid, pid, f['version'], f['aktion'])
            else:
                extra = {k for k in request.form if k.startswith('ort_') or k in ('teilmenge','kauf_ort')}
                f = _form({'version', 'aktion', 'menge_gekauft', 'geschaeft_id', 'neues_geschaeft'} | extra)
                svc.einkaufsstatus_speichern(uid, hid, lid, pid, f['version'], f['aktion'], f['menge_gekauft'], f['geschaeft_id'], f['neues_geschaeft'], {k:f[k] for k in extra} if extra else None)
            flash('Einkaufsstatus gespeichert.', 'success')
            return redirect(url_for('einkaufslisten.detail', einkaufsliste_id=lid, haushalt_id=hid), code=303)
        v, p, geschaefte, admin = svc.einkaufsformular(uid, hid, lid, pid)
        haushalt = haushaltszugriff_erfordern(uid, hid)
    except FEHLER as exc: _fehler(exc)
    return render_template('position_einkauf.html', haushalt=haushalt, verwaltung=v,
                           position=p, geschaefte=geschaefte, administrator=admin)
