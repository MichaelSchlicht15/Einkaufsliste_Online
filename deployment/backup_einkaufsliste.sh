#!/bin/sh
# Linux/systemd; Start durch root, Sicherung selbst unter Dienstkonto.
set -eu
mountpoint -q /srv/einkauf-backups || { echo "Sicherungsdatenträger fehlt." >&2; exit 1; }
stamp=$(date -u +%Y%m%dT%H%M%SZ)
resume=0
finish() {
    rc=$?
    trap - EXIT
    if [ "$resume" = 1 ]; then
        if ! systemctl start einkaufsliste.service; then
            echo "Wiederanlauf fehlgeschlagen." >&2
            exit 1
        fi
    fi
    exit "$rc"
}
trap finish EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
if systemctl is-active --quiet einkaufsliste.service; then
    resume=1
    systemctl stop einkaufsliste.service
fi
runuser -u einkaufsliste -- /opt/einkaufsliste/.venv/bin/python /opt/einkaufsliste/betrieb_610.py backup --data /var/lib/einkaufsliste/data --output "/srv/einkauf-backups/einkaufsliste-$stamp.zip"
