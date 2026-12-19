import io, os, shutil, subprocess
from pathlib import Path
from datetime import datetime
import pymupdf as pdf
from PIL import Image, ImageOps

def prepare(data,name):
    if not 0<len(data)<=10*1024**2: raise ValueError('Dateigröße')
    ext=Path(name).suffix.lower()
    if ext=='.pdf':
        if not data.startswith(b'%PDF-'): raise ValueError('PDF-Kennung')
        with pdf.open(stream=data,filetype='pdf') as doc:
            if doc.needs_pass or not 1<=len(doc)<=5: raise ValueError('PDF-Seiten oder Passwort')
            out=[]
            for page in doc:
                text=page.get_text().strip()
                if text: out.append(text)
                else:
                    if max(page.rect.width,page.rect.height)>2000: raise ValueError('Seitengröße')
                    out.append(page.get_pixmap(matrix=pdf.Matrix(2,2),colorspace=pdf.csGRAY).tobytes('png'))
            return out
    expected={'.jpeg':'JPEG','.jpg':'JPEG','.png':'PNG'}.get(ext)
    if not expected: raise ValueError('Dateiendung')
    with Image.open(io.BytesIO(data)) as im:
        if im.format!=expected or im.width*im.height>20000000 or getattr(im,'n_frames',1)!=1: raise ValueError('Bildformat oder Größe')
        im.verify()
    with Image.open(io.BytesIO(data)) as im:
        im=ImageOps.exif_transpose(im).convert('RGBA')
        bg=Image.new('RGB',im.size,'white')
        bg.paste(im,mask=im.getchannel('A'))
        buf=io.BytesIO()
        ImageOps.autocontrast(bg.convert('L')).save(buf,'PNG')
        return [buf.getvalue()]


def lesen(data, name):
    """Liefert Seitentexte. Keine Speicherung, keine automatische Buchung."""
    pages = prepare(data, name)
    texts = []
    for page in pages:
        if isinstance(page, str):
            texts.append(page)
            continue
        paths = [Path(os.environ[k]) / folder / 'Tesseract-OCR' / 'tesseract.exe'
                 for k in ('ProgramFiles', 'LOCALAPPDATA', 'ProgramFiles(x86)') if os.getenv(k)
                 for folder in ('', 'Programs')]
        exe = next((str(p) for p in paths if p.is_file()), None) or shutil.which('tesseract')
        if not exe:
            raise RuntimeError('Tesseract fehlt')
        cmd = [exe, 'stdin', 'stdout', '-l', 'deu', '--psm', '6']
        env = os.environ.copy()
        env.pop('TESSDATA_PREFIX', None)
        if os.getenv('LOCALAPPDATA'):
            folder = Path(os.environ['LOCALAPPDATA']) / 'Einkaufsliste_Online' / 'tessdata'
            if (folder / 'deu.traineddata').is_file():
                cmd.extend(['--tessdata-dir', str(folder)])
        result = subprocess.run(cmd, input=page, capture_output=True, timeout=30, env=env)
        if result.returncode:
            raise RuntimeError('Deutsche OCR fehlgeschlagen: '+result.stderr.decode('utf8','replace')[:300])
        text = result.stdout.decode('utf8').strip()
        # Bei fehlenden Preisen eine zweite Seitensegmentierung versuchen.
        import re
        money = re.compile(r'\d+[.,]\d{2}\b')
        if not money.search(text):
            retry = cmd.copy()
            retry[retry.index('--psm') + 1] = '4'
            alt = subprocess.run(retry, input=page, capture_output=True, timeout=30, env=env)
            candidate = alt.stdout.decode('utf8', errors='replace').strip()
            if alt.returncode == 0 and money.search(candidate):
                text = candidate
        if not text:
            raise ValueError('Kein Text erkannt')
        texts.append(text)
    return texts
