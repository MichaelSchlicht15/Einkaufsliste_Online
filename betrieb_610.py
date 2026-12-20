"""Privater Serverbetrieb und konsistente Sicherung. Python-Standardbibliothek."""
import argparse
from contextlib import contextmanager, closing
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import sqlite3
import stat
import tempfile
import zipfile

MAIN = "instance/einkaufsliste.db"
BUDGET = "instance/monatsbudget.sqlite3"
MANIFEST = "manifest.json"
CHUNK = 1024 * 1024


def rooted(raw):
    p=Path(raw)
    if not p.is_absolute() or p.resolve()!=p or not p.is_dir():
        raise ValueError("Datenspeicher muss ein vorhandener absoluter Pfad ohne Umleitung sein.")
    if p.is_relative_to(Path(__file__).resolve().parent):
        raise ValueError("Datenspeicher muss außerhalb des Codes liegen.")
    return p


def local_path(root, rel):
    p=PurePosixPath(rel)
    if not p.parts or p.is_absolute() or p.as_posix()!=rel or any(
        x in (".","..") or x.endswith((".", " ")) or ":" in x or "\\" in x
        or any(ord(c)<32 for c in x) or re.fullmatch(r"(?i)(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?",x)
        for x in p.parts):
        raise ValueError("Ungültiger relativer Archivpfad.")
    candidate=root.joinpath(*p.parts)
    if candidate.resolve()!=candidate or not candidate.is_relative_to(root):
        raise ValueError("Pfadumleitung erkannt.")
    return candidate


def allowed(name):
    return name in (MAIN,BUDGET) or name.startswith(("instance/bons/","uploads/"))


@contextmanager
def data_lock(root):
    root=rooted(root)
    p=local_path(root,".betrieb.lock")
    fd=os.open(p,os.O_RDWR|os.O_CREAT,0o600)
    with os.fdopen(fd,"r+b",buffering=0) as f:
        if os.name=="nt":
            import msvcrt
            if os.fstat(f.fileno()).st_size==0:f.write(b"0")
            f.seek(0)
            try:msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
            except OSError as exc:raise RuntimeError("Datenspeicher durch Dienst oder Wartung belegt.") from exc
            try:yield
            finally:
                f.seek(0);msvcrt.locking(f.fileno(),msvcrt.LK_UNLCK,1)
        else:
            import fcntl
            try:fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except OSError as exc:raise RuntimeError("Datenspeicher durch Dienst oder Wartung belegt.") from exc
            try:yield
            finally:fcntl.flock(f,fcntl.LOCK_UN)


def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for piece in iter(lambda:f.read(CHUNK),b""):h.update(piece)
    return h.hexdigest()


def sqlite_copy(source,target):
    if not source.is_file():raise RuntimeError("Datenbank fehlt.")
    if source.resolve()!=source:raise ValueError("Datenbankpfad umgeleitet.")
    target.parent.mkdir(parents=True,exist_ok=True)
    with closing(sqlite3.connect(source.as_uri()+"?mode=ro",uri=True,timeout=5)) as src:
        with closing(sqlite3.connect(target)) as dst:
            src.backup(dst)
            if dst.execute("PRAGMA journal_mode=DELETE").fetchone()[0].lower()!="delete":
                raise RuntimeError("Datenbanksnapshot nicht eigenständig.")


def db_checks(root):
    for rel in (MAIN,BUDGET):
        p=local_path(root,rel)
        if rel==BUDGET and not p.exists():continue
        if not p.is_file():raise RuntimeError("Datenbank fehlt.")
        with closing(sqlite3.connect(p.as_uri()+"?mode=ro",uri=True,timeout=5)) as c:
            if c.execute("PRAGMA integrity_check").fetchall()!=[("ok",)] or c.execute("PRAGMA foreign_key_check").fetchall():
                raise RuntimeError("Datenbankintegrität oder Fremdschlüssel fehlerhaft.")
            if rel==MAIN:
                if not c.execute("SELECT version_num FROM alembic_version").fetchall():
                    raise RuntimeError("Migration fehlt.")
                for path,sha,size in c.execute("SELECT dateipfad,datei_hash,dateigroesse FROM kassenbons WHERE dateipfad IS NOT NULL AND datei_geloescht_am IS NULL"):
                    name="instance/"+path
                    if not name.startswith("instance/bons/"):raise ValueError("Unzulässiger Bonpfad.")
                    receipt=local_path(root,name)
                    if not receipt.is_file() or digest(receipt)!=sha or receipt.stat().st_size!=size:
                        raise RuntimeError("Bondatei fehlt oder Prüfsumme/Größe weicht ab.")
            else:
                c.execute("SELECT haushalt,cent FROM budget LIMIT 1").fetchall()


def collect(root):
    paths=[]
    for base in ("instance/bons","uploads"):
        folder=local_path(root,base)
        if not folder.exists():continue
        if not folder.is_dir():raise ValueError("Datei statt Ablageordner.")
        for path in sorted(folder.rglob("*")):
            rel=path.relative_to(root).as_posix()
            local_path(root,rel)
            if path.is_file():paths.append(rel)
            elif not path.is_dir():raise ValueError("Nicht reguläre Datei in der Ablage.")
    return paths


def create_backup(root, output):
    root=rooted(root)
    output=Path(output)
    if not output.is_absolute() or output.parent.resolve()!=output.parent or not output.parent.is_dir() or output.exists() or output.is_relative_to(root):
        raise ValueError("Neue Sicherungsdatei außerhalb des Datenspeichers in vorhandenem Ordner erforderlich.")
    # Betrieb über das Sperrprofil anhalten. Unabhängige Entwicklungsserver
    # und sonstige Schreiber müssen ebenfalls vorab beendet sein.
    with data_lock(root), tempfile.TemporaryDirectory(prefix=".einkauf-backup-",dir=output.parent) as temp:
        stage=Path(temp).resolve()/"snapshot";stage.mkdir()
        entries=[MAIN]
        if local_path(root,BUDGET).is_file():entries.append(BUDGET)
        elif local_path(root,BUDGET).exists():raise ValueError("Budgetpfad ist keine Datei.")
        for rel in entries:sqlite_copy(local_path(root,rel),local_path(stage,rel))
        for rel in collect(root):
            src=local_path(root,rel);dst=local_path(stage,rel)
            dst.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(src,dst);entries.append(rel)
        if len({n.casefold() for n in entries})!=len(entries):raise ValueError("Kollidierende Pfade.")
        db_checks(stage)
        manifest={"format":1,"created_utc":datetime.now(timezone.utc).isoformat(),
                  "files":{rel:{"size":local_path(stage,rel).stat().st_size,"sha256":digest(local_path(stage,rel))} for rel in entries}}
        archive=Path(temp)/"backup.zip"
        fd=os.open(archive,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
        with os.fdopen(fd,"wb") as stream,zipfile.ZipFile(stream,"w",compression=zipfile.ZIP_DEFLATED,allowZip64=True) as z:
            for rel in entries:z.write(local_path(stage,rel),rel)
            z.writestr(MANIFEST,json.dumps(manifest,ensure_ascii=False,sort_keys=True))
        verify_archive(archive,Path(temp)/"verify")
        # Hardlink veröffentlicht ausschließlich eine vollständig geprüfte Datei.
        # Bei existierendem Ziel schlägt dies fehl, ohne dieses zu überschreiben.
        os.link(archive,output)
        return len(entries)


def verify_archive(archive,stage):
    stage.mkdir(mode=0o700)
    try:
        with zipfile.ZipFile(archive) as z:
            infos=z.infolist();names=[i.filename for i in infos]
            if len(set(n.casefold() for n in names))!=len(names) or MANIFEST not in names:
                raise ValueError("Archivnamen oder Manifest ungültig.")
            mi=z.getinfo(MANIFEST)
            if mi.file_size>16*1024**2:raise ValueError("Manifest zu groß.")
            manifest=json.loads(z.read(mi))
            if manifest.get("format")!=1 or not isinstance(manifest.get("files"),dict):raise ValueError("Sicherungsformat ungültig.")
            files=manifest["files"]
            if MAIN not in files or set(names)!=set(files)|{MANIFEST}:
                raise ValueError("Manifest und Archivbestand weichen ab.")
            if sum(i.file_size for i in infos)>shutil.disk_usage(stage).free:
                raise OSError("Zu wenig Speicher für Wiederherstellung.")
            for info in infos:
                if info.filename==MANIFEST:continue
                name=info.filename
                if not allowed(name) or info.is_dir() or stat.S_ISLNK(info.external_attr>>16):
                    raise ValueError("Nicht erlaubter Archivintrag.")
                out=local_path(stage,name)
                meta=files[name]
                if not isinstance(meta.get("size"),int) or meta["size"]!=info.file_size or not re.fullmatch("[0-9a-f]{64}",meta.get("sha256","")):
                    raise ValueError("Dateimetadaten ungültig.")
                out.parent.mkdir(parents=True,exist_ok=True)
                h=hashlib.sha256();size=0
                fd=os.open(out,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
                with os.fdopen(fd,"wb") as f,z.open(info) as r:
                    for part in iter(lambda:r.read(CHUNK),b""):
                        size+=len(part)
                        if size>meta["size"]:raise ValueError("Dateigröße überschritten.")
                        h.update(part);f.write(part)
                if size!=meta["size"] or h.hexdigest()!=meta["sha256"]:raise ValueError("Dateiprüfsumme ungültig.")
        db_checks(stage)
        return len(files)
    except BaseException:
        shutil.rmtree(stage)
        raise


def restore_backup(archive,target):
    archive=Path(archive)
    target=Path(target)
    if not archive.is_file() or not target.is_absolute() or target.exists() or target.resolve()!=target or not target.parent.is_dir() or target.is_relative_to(Path(__file__).resolve().parent):
        raise ValueError("Wiederherstellung nur in neuem separaten Zielordner.")
    with tempfile.TemporaryDirectory(prefix=".einkauf-restore-",dir=target.parent) as folder:
        stage=Path(folder).resolve()/"data"
        count=verify_archive(archive,stage)
        if target.exists():raise FileExistsError("Ziel während Wiederherstellung angelegt.")
        stage.rename(target)
    return count


def serve(root,port):
    from serve_private import create_private_server
    if os.getenv("EINKAUFSLISTE_DATA_DIR")!=str(root):
        raise ValueError("Datenordner muss in der Umgebung exakt gesetzt sein.")
    with data_lock(root):
        server=create_private_server(port)
        try:
            print("BEREIT",int(server.effective_port),flush=True)
            server.run()
        finally:server.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="action",required=True)
    p=sub.add_parser("serve");p.add_argument("--data",required=True,type=Path);p.add_argument("--port",type=int,default=8050)
    p=sub.add_parser("backup");p.add_argument("--data",required=True,type=Path);p.add_argument("--output",required=True,type=Path)
    p=sub.add_parser("restore");p.add_argument("--archive",required=True,type=Path);p.add_argument("--target",required=True,type=Path)
    args=parser.parse_args()
    if args.action=="serve":serve(rooted(args.data),args.port)
    elif args.action=="backup":print("Sicherung geprüft | Dateien:",create_backup(args.data,args.output))
    else:print("Wiederherstellung geprüft | Dateien:",restore_backup(args.archive,args.target))

if __name__=="__main__":
    main()
