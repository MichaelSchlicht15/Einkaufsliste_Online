"""Regelbasierte Vorschläge. Beträge sind vorzeichenbehaftete Zeilensummen."""
import re
from decimal import Decimal as D, ROUND_HALF_UP
from datetime import datetime
from unicodedata import normalize

PRICE = re.compile(r'(?<!\S)(-?\d{1,7}[.,]\d{2}-?)\s*(?:EUR|€)?\s*[AB]?$', re.I)
MULT = re.compile(r'(?<!\S)(\d{1,5}(?:[.,]\d{1,3})?)\s*(kg|g|l|stk\.?|stück)?\s*[x×*]\s*(\d{1,6}[.,]\d{2,4})(?:\s*(?:€|EUR)(?:/kg)?)?\s*$', re.I)
TOTAL = re.compile(r'(?:gesamt(?:betrag|summe)?|summe|total|zu zahlen|endbetrag)\s*:?$', re.I)
SKIP = re.compile(r'^(?:bar|rückgeld|gegeben|bezahlt|zahlung|karte|ec[- ]?karte|visa|mastercard|mwst|ust|netto|brutto|steuer|zwischensumme|ersparnis|sie sparen|bon[- ]?nr)\b', re.I)


def dez(s):
    return D(s.replace(',', '.'))


def analyse(text):
    rows, totals, notes, dates = [], set(), [], set()
    for raw in text.splitlines():
        line = ' '.join(normalize('NFKC', raw).replace('−', '-').split())
        if not line:
            continue
        if len(line) > 400 or len(rows) >= 300:
            notes.append('Umfang prüfen')
            break
        for stamp in re.findall(r'\b\d{2}\.\d{2}\.\d{4}\b', line):
            try:
                dates.add(datetime.strptime(stamp, '%d.%m.%Y').date())
            except ValueError:
                notes.append('Ungültiges Datum')
        if SKIP.match(line):
            continue
        line = re.sub(r'(\d)([.,]) +(\d{2})(?=\s|$)', r'\1\2\3', line)
        m = PRICE.search(line)
        if not m or m[1].count('-') > 1:
            if re.search(r'\d[.,]\d', line) and not re.search(r'\d{2}\.\d{2}\.\d{4}', line):
                notes.append('Unklare Preiszeile')
            continue
        name = line[:m.start()].strip()
        amount = dez(m[1].strip('-')) * (-1 if '-' in m[1] else 1)
        if TOTAL.fullmatch(name):
            totals.add(amount)
            continue
        if totals:
            continue
        mult = MULT.search(name)
        qty, unit, price = D(1), 'Stk', amount
        if mult:
            name = name[:mult.start()].strip()
            qty, unit, price = dez(mult[1]), mult[2] or 'Stk', dez(mult[3])
            if not qty or (qty * price).quantize(D('0.01'), rounding=ROUND_HALF_UP) != amount:
                notes.append('Menge × Einzelpreis prüfen')
        if not re.search('[a-zäöüß]', name, re.I) or len(name)>255 or re.search(r'\d[.,]\d\d\s*$',name):
            notes.append('Bezeichnung prüfen')
            continue
        kind = 'artikel'
        if re.search(r'\b(?:rabatt|coupon|sofortrabatt|nachlass)\b',name,re.I):
            kind = 'rabatt'
            if amount >= 0:
                notes.append('Rabattvorzeichen prüfen')
        elif re.search('pfand',name,re.I):
            kind = 'pfand'
        elif amount < 0:
            kind = 'retoure'
        rows.append(dict(positionsnummer=len(rows)+1,original_bezeichnung=name,
            positionsart=kind,menge=qty,einheit=unit,einzelpreis=price,
            gesamtpreis=amount,rabatt=max(-amount,D(0)) if kind=='rabatt' else D(0),
            bestaetigt=False))
    total = next(iter(totals)) if len(totals)==1 else None
    calculated = sum((r['gesamtpreis'] for r in rows),D('0.00'))
    if len(dates)>1:
        notes.append('Mehrere Datumsangaben')
    if not rows:
        notes.append('Keine eindeutigen Positionen')
    if total is None:
        notes.append('Bonsumme fehlt oder ist uneindeutig')
    elif calculated != total:
        notes.append('Summenabweichung')
    return dict(rows=rows, total=total, calculated=calculated,
                date=next(iter(dates)) if len(dates)==1 else None,
                notes=list(dict.fromkeys(notes)))
