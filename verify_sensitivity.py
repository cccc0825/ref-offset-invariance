"""Verify and replay the archived REF sensitivity checks in disposable storage."""
from pathlib import Path
import hashlib, tempfile, subprocess, sys, zipfile

here = Path(__file__).resolve().parent
archive = here / 'ref_sensitivity.zip'
if hashlib.sha256(archive.read_bytes()).hexdigest() != '382386cdaacb0b0d3b6b2ccb80ba9d7a2c3be04fb5e849e141488035dcd5679c':
    raise ValueError('Unexpected sensitivity archive digest')
with tempfile.TemporaryDirectory() as tmp:
    with zipfile.ZipFile(archive) as z:
        z.extractall(tmp)
    subprocess.run([sys.executable, '-B', 'verify.py'],cwd=Path(tmp)/'ref_sensitivity',check=True)
