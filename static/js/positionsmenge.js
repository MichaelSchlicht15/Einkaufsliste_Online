/* Phase 6.5.7: exakte ganzzahlige Tausendstel, keine automatische Speicherung. */
(() => {
    'use strict';
    const input = document.getElementById('positionsmenge');
    if (!input) return;
    document.querySelectorAll('button[data-mengenschritt]').forEach(button => {
        button.hidden = false;
        button.addEventListener('click', () => {
            const value = input.value.trim();
            if (!/^[0-9]{1,9}(?:[,.][0-9]{1,3})?$/.test(value)) {
                input.focus();
                return;
            }
            const [whole, fraction = ''] = value.replace(',', '.').split('.');
            const current = Number(whole) * 1000 + Number(fraction.padEnd(3, '0'));
            if (current < 1 || current > 999999999999) { input.focus(); return; }
            const next = Math.min(999999999999, Math.max(1, current + Number(button.dataset.mengenschritt) * 1000));
            const rest = String(next % 1000).padStart(3, '0').replace(/0+$/, '');
            input.value = String(Math.floor(next / 1000)) + (rest ? ',' + rest : '');
            input.focus();
        });
    });
})();
