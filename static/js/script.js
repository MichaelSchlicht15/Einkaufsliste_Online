
"use strict";

/* ============================================================
   Einkaufsliste Online
   Michael Schlicht

   Phase 6.4.7
   Passwort-Sichtbarkeit und Live-Validierung
   ============================================================ */


/* ============================================================
   1. Passwort-Sichtbarkeit
   ============================================================ */

function initialisierePasswortSichtbarkeit() {

    const schaltflaechen = document.querySelectorAll(
        "[data-password-toggle]"
    );

    schaltflaechen.forEach(function (button) {

        const feldId = button.dataset.passwordToggle;
        const passwortFeld = document.getElementById(feldId);

        if (!passwortFeld) {
            return;
        }

        const bezeichnung = feldId === "passwort_wiederholung"
            ? "Passwortwiederholung"
            : "Passwort";

        const svg = button.querySelector("svg");

        function sichtbarkeitSetzen(sichtbar) {

            passwortFeld.type = sichtbar
                ? "text"
                : "password";

            const beschriftung = bezeichnung + (
                sichtbar
                    ? " ausblenden"
                    : " anzeigen"
            );

            button.setAttribute(
                "aria-label",
                beschriftung
            );

            button.setAttribute(
                "title",
                beschriftung
            );

            /* Augensymbol aktualisieren */

            if (svg) {

                const vorhandeneLinie = svg.querySelector(
                    ".password-eye-slash"
                );

                if (vorhandeneLinie) {
                    vorhandeneLinie.remove();
                }

                if (sichtbar) {

                    const linie = document.createElementNS(
                        "http://www.w3.org/2000/svg",
                        "path"
                    );

                    linie.setAttribute("d", "M3 3l18 18");

                    linie.setAttribute(
                        "class",
                        "password-eye-slash"
                    );

                    svg.appendChild(linie);

                }

            }

        }

        /* Passwort standardmäßig verdecken */

        sichtbarkeitSetzen(false);

        /* Klick auf das Augensymbol */

        button.addEventListener("click", function () {

            const aktuellSichtbar =
                passwortFeld.type === "text";

            sichtbarkeitSetzen(!aktuellSichtbar);

        });

        /* Passwort vor dem Absenden wieder verdecken */

        if (passwortFeld.form) {

            passwortFeld.form.addEventListener(
                "submit",
                function () {
                    sichtbarkeitSetzen(false);
                }
            );

        }

        /* Passwort beim Verlassen wieder verdecken */

        window.addEventListener(
            "pagehide",
            function () {
                sichtbarkeitSetzen(false);
            }
        );

        /* Auch nach Browser-Zurück verdeckt darstellen */

        window.addEventListener(
            "pageshow",
            function () {
                sichtbarkeitSetzen(false);
            }
        );

        /* Schaltfläche erst nach Initialisierung anzeigen */

        button.hidden = false;

    });

}


/* ============================================================
   2. Gestaltung der Validierungszustände
   ============================================================ */

function statusSetzen(element, status) {

    if (!element) {
        return;
    }

    element.classList.remove(
        "is-valid",
        "is-invalid"
    );

    if (status === "valid") {

        element.classList.add("is-valid");

    } else if (status === "invalid") {

        element.classList.add("is-invalid");

    }

}


/* ============================================================
   3. Live-Validierung bei der Registrierung
   ============================================================ */

function initialisiereRegistrierung() {

    const formular = document.getElementById(
        "register-form"
    );

    if (!formular) {
        return;
    }

    const passwort = document.getElementById(
        "passwort"
    );

    const wiederholung = document.getElementById(
        "passwort_wiederholung"
    );

    const laengenRegel = document.getElementById(
        "password-length-rule"
    );

    const vergleichsRegel = document.getElementById(
        "password-match-rule"
    );

    const zaehler = document.getElementById(
        "password-counter"
    );

    const rueckmeldung = document.getElementById(
        "password-match-feedback"
    );

    if (
        !passwort ||
        !wiederholung ||
        !laengenRegel ||
        !vergleichsRegel ||
        !zaehler ||
        !rueckmeldung
    ) {
        return;
    }


    /* ========================================================
       3.1 Passwortanforderungen prüfen
       ======================================================== */

    function passwortPruefen() {

        const passwortWert = passwort.value;
        const wiederholungWert = wiederholung.value;

        /*
         * Unicode-Zeichen zählen.
         * Entspricht der Python-Zählweise mit len().
         */

        const laenge = Array.from(passwortWert).length;

        const laengeGueltig =
            laenge >= 12 && laenge <= 128;

        const passwoerterGleich =
            passwortWert.length > 0 &&
            passwortWert === wiederholungWert;


        /* Zeichenzähler */

        zaehler.textContent =
            laenge + (laenge === 1 ? " Zeichen" : " Zeichen");


        /* Passwortlänge */

        const laengenText =
            "Mindestens 12 und maximal 128 Zeichen";

        if (laenge === 0) {

            statusSetzen(laengenRegel, "neutral");
            statusSetzen(zaehler, "neutral");

            laengenRegel.textContent = laengenText;

        } else if (laengeGueltig) {

            statusSetzen(laengenRegel, "valid");
            statusSetzen(zaehler, "valid");

            laengenRegel.textContent =
                laengenText + " – erfüllt";

        } else {

            statusSetzen(laengenRegel, "invalid");
            statusSetzen(zaehler, "invalid");

            laengenRegel.textContent =
                laengenText + " – noch nicht erfüllt";

        }


        /* Passwortübereinstimmung */

        const vergleichsText =
            "Beide Passwörter müssen übereinstimmen";

        if (wiederholungWert.length === 0) {

            statusSetzen(vergleichsRegel, "neutral");
            statusSetzen(rueckmeldung, "neutral");

            vergleichsRegel.textContent = vergleichsText;
            rueckmeldung.textContent = "";

        } else if (passwoerterGleich) {

            statusSetzen(vergleichsRegel, "valid");
            statusSetzen(rueckmeldung, "valid");

            vergleichsRegel.textContent =
                vergleichsText + " – erfüllt";

            rueckmeldung.textContent =
                "Passwörter stimmen überein.";

        } else {

            statusSetzen(vergleichsRegel, "invalid");
            statusSetzen(rueckmeldung, "invalid");

            vergleichsRegel.textContent =
                vergleichsText + " – noch nicht erfüllt";

            rueckmeldung.textContent =
                "Passwörter stimmen nicht überein.";

        }

    }


    /* ========================================================
       3.2 Ereignisse registrieren
       ======================================================== */

    passwort.addEventListener(
        "input",
        passwortPruefen
    );

    wiederholung.addEventListener(
        "input",
        passwortPruefen
    );

    passwort.addEventListener(
        "change",
        passwortPruefen
    );

    wiederholung.addEventListener(
        "change",
        passwortPruefen
    );

    window.addEventListener(
        "pageshow",
        passwortPruefen
    );


    /* Zeichenzähler aktivieren */

    zaehler.hidden = false;


    /* Anfangszustand überprüfen */

    passwortPruefen();

}


/* ============================================================
   4. Anwendung initialisieren
   ============================================================ */

function initialisiereAnwendung() {

    initialisierePasswortSichtbarkeit();

    initialisiereRegistrierung();

}


if (document.readyState === "loading") {

    document.addEventListener(
        "DOMContentLoaded",
        initialisiereAnwendung
    );

} else {

    initialisiereAnwendung();

}
