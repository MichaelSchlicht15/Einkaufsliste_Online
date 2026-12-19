(() => {
  "use strict";
  const panel = document.getElementById("standort");
  if (!panel) return;
  const select = document.getElementById("kauf-ort");
  const button = document.getElementById("orten");
  const info = document.getElementById("ort-info");
  const results = document.getElementById("ort-treffer");
  const valid = (lat, lon) => Number.isFinite(lat) && Number.isFinite(lon) &&
    Math.abs(lat) <= 90 && Math.abs(lon) <= 180;
  const shops = Array.from(select.options).filter(o => o.dataset.lat && o.dataset.lon)
    .map(o => ({option:o, lat:Number(o.dataset.lat), lon:Number(o.dataset.lon)}))
    .filter(g => valid(g.lat, g.lon));
  function distance(lat, lon, g) {
    const rad = Math.PI / 180;
    const a = Math.sin((g.lat-lat)*rad/2)**2 + Math.cos(lat*rad) *
      Math.cos(g.lat*rad) * Math.sin((g.lon-lon)*rad/2)**2;
    return 12742000 * Math.asin(Math.sqrt(Math.min(1, Math.max(0, a))));
  }
  let serial = 0;
  panel.hidden = false;
  function reset() {
    serial++;
    results.replaceChildren();
    info.textContent = "";
    button.disabled = false;
  }
  window.addEventListener("pagehide", reset);
  function fail(text) {
    button.disabled = false;
    info.textContent = text + " Bitte die Filiale manuell auswählen.";
  }
  button.addEventListener("click", () => {
    reset();
    const id = serial;
    if (!shops.length) return fail("Keine weitere aktive Filiale mit Koordinaten verfügbar.");
    if (!window.isSecureContext || !navigator.geolocation)
      return fail("Standortabfrage benötigt HTTPS oder localhost und einen unterstützten Browser.");
    button.disabled = true;
    info.textContent = "Standort wird einmalig ermittelt …";
    try {
      navigator.geolocation.getCurrentPosition(({coords}) => {
        if (serial !== id) return;
        const {latitude:lat, longitude:lon, accuracy:acc} = coords;
        if (!valid(lat, lon) || !Number.isFinite(acc) || acc < 0)
          return fail("Ungültige Standortdaten.");
        button.disabled = false;
        const sorted = shops.map(g => ({option:g.option, d:distance(lat, lon, g)}))
          .sort((a,b) => a.d-b.d);
        const uncertain = acc > 100 || (sorted.length > 1 && sorted[1].d-sorted[0].d <= 2*acc);
        const far = sorted[0].d > 500;
        info.textContent = "Genauigkeit ca. " + Math.ceil(acc) + " m. " +
          (far ? "Keine Filiale im Umkreis von 500 m." : uncertain ?
            "Keine eindeutige Empfehlung. Bitte Filiale prüfen." :
            "Nächste Filiale zuerst. Bitte Auswahl bestätigen.") + " Luftlinie, bis zu fünf Treffer.";
        sorted.slice(0,5).forEach(({option,d},i) => {
          const pick = document.createElement("button");
          pick.type = "button";
          pick.className = "home-button home-button-secondary";
          pick.textContent = (!i && !far && !uncertain ? "Vorschlag · " : "") +
            option.textContent + " · " + (d < 1000 ? Math.round(d)+" m" :
              (d/1000).toLocaleString("de-DE",{maximumFractionDigits:1})+" km");
          pick.addEventListener("click", () => {
            select.value = option.value;
            reset();
            info.textContent = "Ausgewählt: " + option.textContent + ". Bitte Menge prüfen und speichern.";
            select.focus();
          });
          results.append(pick);
        });
      }, err => {
        if (serial === id) fail(({1:"Standortfreigabe abgelehnt.",3:"Zeitüberschreitung."})[err.code]
          || "Standort nicht verfügbar.");
      }, {enableHighAccuracy:true, maximumAge:0, timeout:12000});
    } catch { fail("Standortzugriff nicht möglich."); }
  });
  select.addEventListener("change", reset);
})();
