import sys
import subprocess

try:
    import fitz
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "PyMuPDF"])
    import fitz

doc = fitz.open('CharlieChaplin_s1_pC_78H 2.pdf')
with open('lyrics.txt', 'w', encoding='utf-8') as f:
    f.write('--- PAGE 1 ---\n')
    f.write(doc[0].get_text())
    if len(doc) > 1:
        f.write('\n--- PAGE 2 ---\n')
        f.write(doc[1].get_text())
