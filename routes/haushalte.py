"""
Geschuetzte HTTP-Routen der Haushaltsverwaltung.

Projekt: Einkaufsliste Online
Phase: 6.5.4 - Einkaufslisten erstellen und anzeigen

Der Blueprint wird in einem spaeteren Arbeitsschritt
in die bestehende Flask-Anwendung eingebunden.

Alle Benutzer-IDs stammen aus Flask-Login.
Die fachliche Berechtigungspruefung erfolgt im
bereits getesteten Haushaltsservice.
"""

from flask import (
    Blueprint,
    abort,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    url_for
)

from flask_login import (
    current_user,
    login_required
)

from sqlalchemy.exc import SQLAlchemyError

from services.haushalt_service import (
    STANDARD_HAUSHALTSNAME,
    MAX_HAUSHALTSNAME,
    HaushaltsBerechtigungsfehler,
    HaushaltsValidierungsfehler,
    HaushaltsDatenbankfehler,
    aktive_haushalte,
    haushalt_einrichten
)


haushalte_bp = Blueprint(
    "haushalte",
    __name__,
    url_prefix="/haushalte"
)


ERLAUBTE_FORMULARFELDER = frozenset({
    "csrf_token",
    "name"
})


def _benutzer_id():

    """
    Ermittelt die authentifizierte Benutzer-ID.

    Benutzer-IDs aus Formularen, URLs oder
    anderen Client-Eingaben werden nicht verwendet.
    """

    if (
        not current_user.is_authenticated
        or not current_user.is_active
    ):

        abort(403)

    benutzer_id = current_user.id

    if (
        type(benutzer_id) is not int
        or not 1 <= benutzer_id <= 2**63 - 1
    ):

        abort(403)

    return benutzer_id


def _formularname_lesen():

    """
    Liest genau einen Haushaltsnamen.

    Unerwartete oder mehrfach vorhandene
    Formularfelder werden zurueckgewiesen.

    Die fachliche Namensvalidierung uebernimmt
    der Haushaltsservice.
    """

    if request.mimetype not in (
        "application/x-www-form-urlencoded",
        "multipart/form-data"
    ):

        abort(415)

    if request.files:

        abort(400)

    if not set(request.form.keys()).issubset(
        ERLAUBTE_FORMULARFELDER
    ):

        abort(400)

    if len(
        request.form.getlist("csrf_token")
    ) != 1:

        abort(400)

    namen = request.form.getlist("name")

    if len(namen) != 1:

        abort(400)

    return namen[0]


@haushalte_bp.get("/")
@login_required
def uebersicht():

    """
    Zeigt die aktiven Haushalte des angemeldeten
    Benutzers an.

    Dieser Seitenaufruf legt keine Haushalte
    oder Mitgliedschaften an.
    """

    benutzer_id = _benutzer_id()

    try:

        haushalte = aktive_haushalte(
            benutzer_id
        )

    except SQLAlchemyError:

        current_app.logger.error(
            "Haushaltsuebersicht konnte nicht geladen werden."
        )

        abort(503)

    return render_template(
        "haushalte.html",
        haushalte=haushalte,
        standardname=STANDARD_HAUSHALTSNAME,
        max_haushaltsname=MAX_HAUSHALTSNAME
    )


@haushalte_bp.post("/einrichten")
@login_required
def einrichten():

    """
    Richtet einen persoenlichen Haushalt ein.

    Bereits vorhandene aktive Mitgliedschaften
    werden durch den Haushaltsservice erkannt.

    Die erste Einrichtung erfolgt ausschliesslich
    nach einer ausdruecklichen POST-Anfrage.
    """

    benutzer_id = _benutzer_id()

    name = _formularname_lesen()

    try:

        ergebnis = haushalt_einrichten(
            benutzer_id=benutzer_id,
            name=name
        )

    except HaushaltsValidierungsfehler as fehler:

        flash(
            str(fehler),
            "error"
        )

        return redirect(
            url_for("haushalte.uebersicht"),
            code=303
        )

    except HaushaltsBerechtigungsfehler:

        abort(403)

    except (
        HaushaltsDatenbankfehler,
        SQLAlchemyError
    ):

        current_app.logger.error(
            "Haushaltseinrichtung fehlgeschlagen."
        )

        abort(503)

    if ergebnis.neu_erstellt:

        flash(
            "Dein Haushalt wurde erfolgreich eingerichtet.",
            "success"
        )

    else:

        flash(
            "Du besitzt bereits eine aktive Haushaltsmitgliedschaft.",
            "success"
        )

    return redirect(
        url_for("haushalte.uebersicht"),
        code=303
    )


from services.haushalt_service import mitglieder_anzeigen, mitglied_verwalten


@haushalte_bp.route('/<int:haushalt_id>/mitglieder', methods=['GET','POST'])
@login_required
def mitglieder(haushalt_id):
    uid=_benutzer_id()
    if not 1<=haushalt_id<=2**63-1 or request.args:
        abort(400)
    try:
        h, personen=mitglieder_anzeigen(uid,haushalt_id)
        if request.method=='POST':
            if not h.ist_administrator:
                abort(403)
            if request.mimetype not in ('application/x-www-form-urlencoded','multipart/form-data') or request.files:
                abort(400)
            aktion=request.form.get('aktion','')
            fields={'csrf_token','aktion'}|({'email'} if aktion=='hinzufuegen' else {'mitglied_id','version'}|({'rolle'} if aktion=='rolle' else set()))
            if aktion not in ('hinzufuegen','rolle','deaktivieren','reaktivieren') or set(request.form)!=fields or any(len(request.form.getlist(k))!=1 for k in fields):
                abort(400)
            args={}
            if aktion=='hinzufuegen': args['email']=request.form['email']
            else:
                v=request.form['mitglied_id']
                if not v.isascii() or not v.isdecimal() or len(v)>19 or not 1<=int(v)<=2**63-1: abort(400)
                args.update(mitglied_id=int(v),version=request.form['version'],rolle=request.form.get('rolle',''))
            mitglied_verwalten(uid,haushalt_id,aktion,**args)
            flash('Mitgliedschaft gespeichert.','success')
            return redirect(url_for('haushalte.mitglieder',haushalt_id=haushalt_id),code=303)
        return render_template('haushalt_mitglieder.html',haushalt=h,personen=personen,uid=uid)
    except HaushaltsBerechtigungsfehler:
        abort(403)
    except HaushaltsValidierungsfehler as e:
        flash(str(e),'error')
        return render_template('haushalt_mitglieder.html',haushalt=h,personen=personen,uid=uid),409
    except (HaushaltsDatenbankfehler,SQLAlchemyError):
        current_app.logger.error('Mitgliederverwaltung fehlgeschlagen.')
        abort(503)
