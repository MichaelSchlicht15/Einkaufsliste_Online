"""Einmaliger, additiver Import fuer bestehende aktive Haushalte. SQLite only."""
import argparse
from contextlib import closing
import datetime as dt
import hashlib
import os
from pathlib import Path
import sqlite3
import sys
from services.standardkategorien import fehlende_standardkategorien, standardkategorien_ergaenzen


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def checked(db):
    require(db.execute('PRAGMA integrity_check').fetchall() == [('ok',)], 'SQLite-Integritaet fehlerhaft')
    require(db.execute('PRAGMA foreign_key_check').fetchone() is None, 'Fremdschluesselfehler')


def quote(name):
    return '"' + name.replace('"', '""') + '"'


def fingerprints(db):
    out = {}
    for (name,) in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"):
        if name == 'kategorien':
            continue
        columns = [r[1] for r in db.execute('PRAGMA table_info(' + quote(name) + ')')]
        if not columns:
            raise RuntimeError('Tabelle ohne Spalten')
        digest = hashlib.sha256()
        for row in db.execute('SELECT * FROM ' + quote(name) + ' ORDER BY ' + ','.join(map(quote, columns))):
            digest.update(repr(tuple(row)).encode('utf-8') + b'\n')
        out[name] = digest.hexdigest()
    return out


def category_snapshot(db):
    return {row[0]: tuple(row) for row in db.execute('SELECT * FROM kategorien ORDER BY id')}


def require_schema(db):
    cols = {r[1] for r in db.execute('PRAGMA table_info(kategorien)')}
    require(cols == {'id','haushalt_id','name','beschreibung','symbol','sortierung','aktiv'}, 'Kategorie-Schema abweichend')
    require({'id','aktiv'}.issubset({r[1] for r in db.execute('PRAGMA table_info(haushalte)')}), 'Haushalts-Schema abweichend')
    require(not db.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND tbl_name='kategorien'").fetchone(), 'Unerwarteter Kategorie-Trigger')
    unique = False
    for idx in db.execute('PRAGMA index_list(kategorien)'):
        if idx[2] and not idx[4]:
            keys = [r[2] for r in db.execute('PRAGMA index_info(' + quote(idx[1]) + ')')]
            unique |= keys == ['haushalt_id','name']
    require(unique, 'Eindeutiger Haushalts-/Kategorienamensindex fehlt')


def run(path, apply=False, backup_dir=None):
    require(path.is_file() and not path.is_symlink(), 'Datenbank fehlt oder ist Verweis')
    path = path.resolve()
    uri = path.as_uri() + ('?mode=rw' if apply else '?mode=ro')
    db = sqlite3.connect(uri, uri=True, timeout=30, isolation_level=None)
    try:
        db.execute('PRAGMA foreign_keys=ON')
        db.execute('BEGIN IMMEDIATE' if apply else 'BEGIN')
        require_schema(db)
        checked(db)
        ids = [r[0] for r in db.execute('SELECT id FROM haushalte WHERE aktiv=1 ORDER BY id')]
        plans = {hid: fehlende_standardkategorien(db.execute, hid) for hid in ids}
        count = sum(map(len, plans.values()))
        print('Aktive Haushalte:', len(ids), 'Fehlende Standardkategorien:', count, flush=True)
        if not apply or not count:
            db.rollback()
            print('Keine Aenderung vorgenommen.')
            return count
        require(backup_dir is not None and backup_dir.is_dir() and not backup_dir.is_symlink(), 'Vorhandenes privates Backup-Verzeichnis erforderlich')
        if os.name == 'posix':
            require(backup_dir.stat().st_mode & 0o077 == 0, 'Backup-Verzeichnis muss privat (0700) sein')
        stamp = dt.datetime.now(dt.timezone.utc).strftime('%Y%m%d_%H%M%S_%f')
        backup = backup_dir / ('vor_phase137_' + stamp + '.db')
        fd = os.open(backup, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        os.close(fd)
        # Separate read-only connection: writer lock prevents intervening changes.
        with closing(sqlite3.connect(path.as_uri() + '?mode=ro', uri=True)) as src, closing(sqlite3.connect(backup)) as dst:
            src.backup(dst)
            dst.commit()
            checked(dst)
            require(fingerprints(dst) == fingerprints(db) and category_snapshot(dst) == category_snapshot(db), 'Backup-Daten abweichend')
        print('[OK] Verifiziertes SQLite-Backup:', backup, flush=True)
        old = category_snapshot(db)
        other = fingerprints(db)
        inserted = sum(standardkategorien_ergaenzen(db.execute, hid) for hid in ids)
        new = category_snapshot(db)
        require(inserted == count and len(new) == len(old) + count, 'Anzahl abweichend')
        require(all(new.get(k) == v for k,v in old.items()), 'Bestehende Kategorie veraendert')
        require(fingerprints(db) == other, 'Andere Daten geaendert')
        require(all(not fehlende_standardkategorien(db.execute, hid) for hid in ids), 'Unvollstaendig')
        checked(db)
        db.commit()
        print('[OK] Import committed:', inserted, 'Kategorien; vorhandene Daten unveraendert.')
        return inserted
    except BaseException:
        if db.in_transaction:
            db.rollback()
        raise
    finally:
        db.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', required=True, type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--plan', action='store_true')
    mode.add_argument('--apply', action='store_true')
    parser.add_argument('--backup-dir', type=Path)
    parser.add_argument('--bestaetigt', action='store_true', help='Nur nach Wartungsfreigabe und gepruefter DB/Sicherung verwenden.')
    a = parser.parse_args()
    require(not a.apply or a.bestaetigt, 'Import erfordert explizite Wartungsfreigabe')
    run(a.db, a.apply, a.backup_dir)
    print('EXIT CODE: 0')


if __name__ == '__main__':
    try:
        main()
    except (Exception, KeyboardInterrupt) as e:
        print('ABBRUCH:', e, flush=True)
        print('EXIT CODE: 1', flush=True)
        sys.exit(1)
