"""Génère les pages de suite et les fusionne après les 10 pages originales (jamais modifiées).

Usage :  python build.py            -> output/suite.pdf + output/Droit_obligations_complet.pdf
Pour ajouter des pages : créer content/<module>.py avec une liste PAGES (une fonction par page),
puis l'ajouter dans MODULES ci-dessous (dans l'ordre du cours).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from reportlab.pdfgen import canvas
from pypdf import PdfReader, PdfWriter
from engine.draw import Page, W, H
from content import cours1_a, cours1_b, cours1_c, cours1_d, cours1_e, cours1_f, cours2_a, cours2_b, cours2_c, cours2_d, cours3_a

MODULES = [cours1_a, cours1_b, cours1_c, cours1_d, cours1_e, cours1_f, cours2_a, cours2_b, cours2_c, cours2_d, cours3_a]          # ordre du cours
START = 11                    # numéro de la première page nouvelle
ORIGINAL = os.path.join(HERE, 'original', 'Droit_obligations_Noteshelf1.pdf')
OUT = os.path.join(HERE, 'output')
os.makedirs(OUT, exist_ok=True)

pages = [fn for m in MODULES for fn in m.PAGES]
suite = os.path.join(OUT, 'suite.pdf')
c = canvas.Canvas(suite, pagesize=(W, H))
c.setTitle('Droit des obligations - suite')
for i, fn in enumerate(pages):
    P = Page(c, START + i)
    fn(P)
    P.footer()
    flag = '  <-- DÉBORDE' if P.y < 40 else ''
    print(f'page {START + i} ({fn.__name__}) : y final = {P.y:.0f}{flag}')
    c.showPage()
c.save()

w = PdfWriter()
for src in (ORIGINAL, suite):
    for pg in PdfReader(src).pages:
        w.add_page(pg)
final = os.path.join(OUT, 'Droit_obligations_complet.pdf')
with open(final, 'wb') as f:
    w.write(f)
print('OK :', final, '-', len(w.pages), 'pages')
