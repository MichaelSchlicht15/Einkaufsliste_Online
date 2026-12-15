"""
Geschuetzte HTTP-Routen der Einkaufslistenverwaltung.

Projekt: Einkaufsliste Online
Phase: 6.5.4 - Einkaufslisten erstellen und anzeigen

Alle Benutzer-IDs stammen aus Flask-Login.

Haushalts- und Listen-IDs aus HTTP-Anfragen
werden als untrusted input behandelt.

Die fachliche Berechtigungspruefung und die
Datenbankspeicherung erfolgen in den Services.

Der Blueprint und die HTML-Templates werden
in weiteren Arbeitsschritten integriert.
"""

import re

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

from flask_login import login_required

from sqlalchemy.exc import SQLAlchemyError

from routes.haushalte import _benutzer_id

from services.haushalt_service import (
    HaushaltsBerechtigungsfehler,
    haushaltszugriff_erfordern
)

from services.einkaufslisten_service import (
    MAX_LISTENNAME,
    MAX_NOTIZ,
    GUELTIGE_LISTENSTATUS,
    EinkaufslistenValidierungsfehler,
    EinkaufslistenNichtGefunden,
    EinkaufslistenDatenbankfehler,
    einkaufsliste_erstellen,
    einkaufslisten_anzeigen,
    einkaufsliste_abrufen,
    einkaufsliste_verwaltung,
    einkaufsliste_aendern,
    EinkaufslistenKonflikt
)


einkaufslisten_bp = Blueprint(
    "einkaufslisten",
    __name__,
    url_prefix="/einkaufslisten"
)


MAX_SQLITE_ID = 2**63 - 1


ERLAUBTE_FORMULARFELDER = frozenset({
    "csrf_token",
    "name",
    "geplant_am",
    "notiz"
})


def _id_lesen(wert, fehlercode=400):
    """Prueft eine ID aus einer HTTP-Anfrage."""

    if not isinstance(wert, str):

        abort(fehlercode)

    if re.fullmatch(
        r"[1-9][0-9]{0,18}",
        wert
    ) is None:

        abort(fehlercode)

    nummer = int(wert)

    if not 1 <= nummer <= MAX_SQLITE_ID:

        abort(fehlercode)

    return nummer


def _haushalt_id_lesen(mit_status=False, mit_positionsstatus=False):
    """Liest die explizite Haushaltsauswahl."""

    erlaubte_parameter = {"haushalt_id"}
    if mit_positionsstatus:
        erlaubte_parameter.add("positionsstatus")

    if mit_status:

        erlaubte_parameter.add("status")

    if not set(request.args.keys()).issubset(
        erlaubte_parameter
    ):

        abort(400)

    haushaltswerte = request.args.getlist(
        "haushalt_id"
    )

    if len(haushaltswerte) != 1:

        abort(400)

    return _id_lesen(
        haushaltswerte[0]
    )


def _status_lesen():
    """Liest einen optionalen Statusfilter."""

    statuswerte = request.args.getlist(
        "status"
    )

    if not statuswerte:

        return None

    if len(statuswerte) != 1:

        abort(400)

    status = statuswerte[0]

    if status not in GUELTIGE_LISTENSTATUS:

        abort(400)

    return status


def _formular_lesen():
    """Liest ausschliesslich erlaubte Formularfelder."""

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

    for feld in request.form.keys():

        if len(request.form.getlist(feld)) != 1:

            abort(400)

    if len(
        request.form.getlist("csrf_token")
    ) != 1:

        abort(400)

    if len(
        request.form.getlist("name")
    ) != 1:

        abort(400)

    return {

        "name": request.form["name"],

        "geplant_am": request.form.get(
            "geplant_am",
            ""
        ),

        "notiz": request.form.get(
            "notiz",
            ""
        )
    }


def _haushalt_erfordern(
    benutzer_id,
    haushalt_id
):
    """Liefert den berechtigten aktiven Haushalt."""

    return haushaltszugriff_erfordern(
        benutzer_id,
        haushalt_id
    )


def _datenbankfehler():
    """Gibt keine technischen Fehlerdetails aus."""

    current_app.logger.error(
        "Einkaufslisten-Anfrage konnte nicht verarbeitet werden."
    )

    abort(503)


def _formular_anzeigen(
    haushalt,
    formular=None,
    fehler=None,
    statuscode=200
):
    """Bereitet das spaetere HTML-Formular vor."""

    if formular is None:

        formular = {

            "name": "",

            "geplant_am": "",

            "notiz": ""
        }

    # Ueberlange, abgewiesene Eingaben nicht
    # unbegrenzt in die HTML-Antwort uebernehmen.

    formular = {

        "name": formular["name"][:MAX_LISTENNAME],

        "geplant_am": formular["geplant_am"][:10],

        "notiz": formular["notiz"][:MAX_NOTIZ]
    }

    return render_template(

        "einkaufsliste_formular.html",

        haushalt=haushalt,

        formular=formular,

        fehler=fehler,

        max_listenname=MAX_LISTENNAME,

        max_notiz=MAX_NOTIZ

    ), statuscode


@einkaufslisten_bp.get("/")
@login_required
def uebersicht():
    """Zeigt Einkaufslisten eines berechtigten Haushalts."""

    benutzer_id = _benutzer_id()

    if not request.args:

        return redirect(
            url_for("haushalte.uebersicht")
        )

    haushalt_id = _haushalt_id_lesen(
        mit_status=True
    )

    status = _status_lesen()

    try:

        listen = einkaufslisten_anzeigen(

            benutzer_id=benutzer_id,

            haushalt_id=haushalt_id,

            status=status
        )

        haushalt = _haushalt_erfordern(
            benutzer_id,
            haushalt_id
        )

    except HaushaltsBerechtigungsfehler:

        abort(403)

    except EinkaufslistenValidierungsfehler:

        abort(400)

    except (
        EinkaufslistenDatenbankfehler,
        SQLAlchemyError
    ):

        _datenbankfehler()

    return render_template(

        "einkaufslisten.html",

        haushalt=haushalt,

        listen=listen,

        status=status,

        statuswerte=GUELTIGE_LISTENSTATUS
    )


@einkaufslisten_bp.get("/neu")
@login_required
def formular():
    """Zeigt das Formular zum Anlegen einer Liste."""

    benutzer_id = _benutzer_id()

    haushalt_id = _haushalt_id_lesen()

    try:

        haushalt = _haushalt_erfordern(
            benutzer_id,
            haushalt_id
        )

    except HaushaltsBerechtigungsfehler:

        abort(403)

    except SQLAlchemyError:

        _datenbankfehler()

    return _formular_anzeigen(
        haushalt
    )


@einkaufslisten_bp.post("/neu")
@login_required
def erstellen():
    """Speichert eine neue Einkaufsliste."""

    benutzer_id = _benutzer_id()

    haushalt_id = _haushalt_id_lesen()

    eingaben = _formular_lesen()

    try:

        liste = einkaufsliste_erstellen(

            benutzer_id=benutzer_id,

            haushalt_id=haushalt_id,

            name=eingaben["name"],

            geplant_am=eingaben["geplant_am"],

            notiz=eingaben["notiz"]
        )

    except EinkaufslistenValidierungsfehler as fehler:

        try:

            haushalt = _haushalt_erfordern(
                benutzer_id,
                haushalt_id
            )

        except HaushaltsBerechtigungsfehler:

            abort(403)

        except SQLAlchemyError:

            _datenbankfehler()

        return _formular_anzeigen(

            haushalt=haushalt,

            formular=eingaben,

            fehler=str(fehler),

            statuscode=400
        )

    except HaushaltsBerechtigungsfehler:

        abort(403)

    except (
        EinkaufslistenDatenbankfehler,
        SQLAlchemyError
    ):

        _datenbankfehler()

    flash(

        "Deine Einkaufsliste wurde erfolgreich erstellt.",

        "success"
    )

    return redirect(

        url_for(

            "einkaufslisten.detail",

            einkaufsliste_id=liste.id,

            haushalt_id=haushalt_id
        ),

        code=303
    )


@einkaufslisten_bp.get("/<einkaufsliste_id>")
@login_required
def detail(einkaufsliste_id):
    """Zeigt eine einzelne berechtigte Einkaufsliste."""

    benutzer_id = _benutzer_id()

    haushalt_id = _haushalt_id_lesen(mit_positionsstatus=True)
    filterwerte = request.args.getlist("positionsstatus")
    if len(filterwerte) > 1 or (filterwerte and filterwerte[0] not in ("alle", "offen", "teilweise", "erledigt", "storniert")):
        abort(400)
    positionsstatus = filterwerte[0] if filterwerte else "alle"

    einkaufsliste_id = _id_lesen(
        einkaufsliste_id,
        fehlercode=404
    )

    try:

        verwaltung = einkaufsliste_verwaltung(

            benutzer_id=benutzer_id,

            haushalt_id=haushalt_id,

            einkaufsliste_id=einkaufsliste_id
        )

        haushalt = _haushalt_erfordern(
            benutzer_id,
            haushalt_id
        )

    except HaushaltsBerechtigungsfehler:

        abort(403)

    except EinkaufslistenNichtGefunden:

        abort(404)

    except (
        EinkaufslistenDatenbankfehler,
        SQLAlchemyError
    ):

        _datenbankfehler()

    return render_template(

        "einkaufsliste_detail.html",

        haushalt=haushalt,

        liste=verwaltung.liste,
        verwaltung=verwaltung, positionsstatus=positionsstatus
    )


# Phase 6.5.5 - geschuetzte Verwaltung

def _verwaltungsformular_lesen(aktion):
    if request.mimetype not in ("application/x-www-form-urlencoded", "multipart/form-data"):
        abort(415)
    felder = {"csrf_token", "version"}
    if aktion == "bearbeiten":
        felder |= {"name", "geplant_am", "notiz"}
    elif aktion == "loeschen":
        felder.add("bestaetigung")
    if request.files or set(request.form) != felder:
        abort(400)
    if any(len(request.form.getlist(feld)) != 1 for feld in felder):
        abort(400)
    return request.form


def _verwaltungsfehler(fehler):
    if isinstance(fehler, HaushaltsBerechtigungsfehler):
        abort(403)
    if isinstance(fehler, EinkaufslistenNichtGefunden):
        abort(404)
    if isinstance(fehler, EinkaufslistenKonflikt):
        abort(409, description=str(fehler))
    if isinstance(fehler, EinkaufslistenValidierungsfehler):
        abort(400, description=str(fehler))
    _datenbankfehler()


@einkaufslisten_bp.get("/<einkaufsliste_id>/verwalten/<aktion>")
@login_required
def verwaltungsformular(einkaufsliste_id, aktion):
    if aktion not in ("bearbeiten", "loeschen"):
        abort(404)
    benutzer_id = _benutzer_id()
    haushalt_id = _haushalt_id_lesen()
    ident = _id_lesen(einkaufsliste_id, fehlercode=404)
    try:
        verwaltung = einkaufsliste_verwaltung(benutzer_id, haushalt_id, ident)
        haushalt = _haushalt_erfordern(benutzer_id, haushalt_id)
        if aktion == "loeschen" and not haushalt.ist_administrator:
            abort(403)
        if not getattr(verwaltung, aktion):
            abort(409, description="Diese Aktion ist im aktuellen Zustand nicht erlaubt.")
    except (HaushaltsBerechtigungsfehler, EinkaufslistenNichtGefunden,
            EinkaufslistenDatenbankfehler, SQLAlchemyError) as fehler:
        _verwaltungsfehler(fehler)
    return render_template("einkaufsliste_verwalten.html", haushalt=haushalt,
                           liste=verwaltung.liste, verwaltung=verwaltung, aktion=aktion)


@einkaufslisten_bp.post("/<einkaufsliste_id>/verwalten/<aktion>")
@login_required
def verwalten(einkaufsliste_id, aktion):
    if aktion not in ("bearbeiten", "abschliessen", "archivieren", "loeschen"):
        abort(404)
    benutzer_id = _benutzer_id()
    haushalt_id = _haushalt_id_lesen()
    ident = _id_lesen(einkaufsliste_id, fehlercode=404)
    formular = _verwaltungsformular_lesen(aktion)
    try:
        einkaufsliste_aendern(benutzer_id, haushalt_id, ident, aktion,
            formular["version"], name=formular.get("name"),
            geplant_am=formular.get("geplant_am"), notiz=formular.get("notiz"),
            bestaetigt=formular.get("bestaetigung") == "ja")
    except (HaushaltsBerechtigungsfehler, EinkaufslistenNichtGefunden,
            EinkaufslistenKonflikt, EinkaufslistenValidierungsfehler,
            EinkaufslistenDatenbankfehler, SQLAlchemyError) as fehler:
        _verwaltungsfehler(fehler)
    flash({"bearbeiten": "Einkaufsliste gespeichert.",
           "abschliessen": "Einkaufsliste abgeschlossen.",
           "archivieren": "Einkaufsliste archiviert.",
           "loeschen": "Einkaufsliste geloescht."}[aktion], "success")
    if aktion == "loeschen":
        return redirect(url_for("einkaufslisten.uebersicht", haushalt_id=haushalt_id), code=303)
    return redirect(url_for("einkaufslisten.detail", einkaufsliste_id=ident,
                            haushalt_id=haushalt_id), code=303)
