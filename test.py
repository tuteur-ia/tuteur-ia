"""Test discret : n'affiche que des messages génériques, ne publie rien."""
import pathlib, subprocess, sys

def check(n, ok):
    print(f"test {n}: {'OK' if ok else 'ECHEC'}")
    return ok

def filled(folder):
    files = [p for p in pathlib.Path(folder).glob("*") if p.is_file()]
    return bool(files) and all(p.stat().st_size > 0 for p in files)

def pdf_ok():
    pdf = pathlib.Path("5eme as/MA-5AS-M_copie.pdf")
    if not pdf.is_file():
        return False
    r = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True)
    return r.returncode == 0 and len(r.stdout.strip()) > 200

results = [check(1, filled("prompts")), check(2, filled("scenarios")), check(3, pdf_ok())]
sys.exit(0 if all(results) else 1)
