"""Moteur de dessin : style cahier Noteshelf (page 420 x 896 pt, fond quadrillé, polices manuscrites)."""
import os, math
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.lib.colors import HexColor, Color
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER

W, H = 420, 896
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts')
for _n, _f in [('Patrick', 'PatrickHand-Regular.ttf'), ('Brush', 'CaveatBrush-Regular.ttf'),
               ('Kalam', 'Kalam-Regular.ttf'), ('KalamB', 'Kalam-Bold.ttf'), ('Indie', 'IndieFlower-Regular.ttf')]:
    pdfmetrics.registerFont(TTFont(_n, os.path.join(FONTS, _f)))
registerFontFamily('Kalam', normal='Kalam', bold='KalamB', italic='Kalam', boldItalic='KalamB')
registerFontFamily('Patrick', normal='Patrick', bold='Patrick', italic='Patrick', boldItalic='Patrick')
registerFontFamily('Brush', normal='Brush', bold='Brush', italic='Brush', boldItalic='Brush')
registerFontFamily('Indie', normal='Indie', bold='Indie', italic='Indie', boldItalic='Indie')

RED, ORANGE, GREEN, BLUE = HexColor('#c8203c'), HexColor('#e8821e'), HexColor('#2e9a5a'), HexColor('#2a4bb5')
PURPLE, TEAL, INK, GREY = HexColor('#7b3fb0'), HexColor('#1a8c7a'), HexColor('#22308f'), HexColor('#9aa0b0')
YELLOW = HexColor('#fdeea0')
WHITE = HexColor('#ffffff')


def tint(color, t):
    """Éclaircit une couleur (t = part de couleur conservée, 0..1)."""
    return Color(1 - (1 - color.red) * t, 1 - (1 - color.green) * t, 1 - (1 - color.blue) * t)


def _hex(color):
    return '#%02x%02x%02x' % (int(color.red * 255), int(color.green * 255), int(color.blue * 255))


def col(text, color, bold=True):
    t = f'<b>{text}</b>' if bold else text
    return f'<font color="{_hex(color)}">{t}</font>'


def red(t): return col(t, RED)
def blue(t): return col(t, BLUE)
def green(t): return col(t, GREEN)
def orange(t): return col(t, ORANGE)
def purple(t): return col(t, PURPLE)
def mark(t): return f'<span backColor="#fff0a0">{t}</span>'


def _style(font, size, color, leading=None, align=TA_LEFT):
    return ParagraphStyle('s', fontName=font, fontSize=size, leading=leading or size * 1.38,
                          textColor=color, alignment=align)


class Page:
    def __init__(self, c, num):
        self.c, self.num, self.y = c, num, H - 46
        self._bg()

    def _bg(self):
        c = self.c
        c.setFillColor(HexColor('#fdfdfa')); c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setStrokeColor(HexColor('#e1e9f6')); c.setLineWidth(0.4)
        for x in range(0, W + 1, 14): c.line(x, 0, x, H)
        c.setStrokeColor(HexColor('#c6d6ef')); c.setLineWidth(0.6)
        for i in range(0, H // 14 + 2): c.line(0, H - i * 14, W, H - i * 14)

    def footer(self):
        self.c.setFont('Indie', 8); self.c.setFillColor(GREY)
        self.c.drawRightString(W - 24, 22, f'droit · p. {self.num}')

    # ---- texte -------------------------------------------------
    def para(self, text, x=28, w=364, size=10.5, color=INK, font='Kalam', align=TA_LEFT, gap=8, leading=None):
        p = Paragraph(text, _style(font, size, color, leading, align))
        _, h = p.wrap(w, 2000)
        p.drawOn(self.c, x, self.y - h)
        self.y -= h + gap
        return h

    def pill(self, text, x=28):
        c = self.c
        tw = c.stringWidth(text, 'Kalam', 8.5)
        c.setFillColor(RED); c.roundRect(x, self.y - 14, tw + 20, 18, 9, stroke=0, fill=1)
        c.setFillColor(WHITE); c.setFont('Kalam', 8.5); c.drawString(x + 10, self.y - 9, text)
        self.y -= 32

    def section(self, n, title, color=TEAL):
        c, y = self.c, self.y
        c.setStrokeColor(color); c.setLineWidth(1.6); c.circle(40, y - 12, 10, stroke=1, fill=0)
        c.setFillColor(color); c.setFont('Kalam', 11); c.drawCentredString(40, y - 16, str(n))
        c.setFont('Brush', 22); c.drawString(58, y - 19, title)
        tw = c.stringWidth(title, 'Brush', 22)
        p = c.beginPath(); xx, yy = 58, y - 26; p.moveTo(xx, yy)
        while xx < 58 + tw:
            p.curveTo(xx + 4, yy + 1.6, xx + 10, yy - 1.6, xx + 14, yy); xx += 14
        c.setLineWidth(1.3); c.drawPath(p, stroke=1, fill=0)
        self.y = y - 46

    def subtitle(self, text, color=PURPLE, size=15):
        c = self.c
        c.setFont('Brush', size); c.setFillColor(color); c.drawString(28, self.y - size, text)
        tw = c.stringWidth(text, 'Brush', size)
        c.setStrokeColor(color); c.setLineWidth(1.1); c.line(28, self.y - size - 3, 28 + tw, self.y - size - 3)
        self.y -= size + 14

    def bullets(self, items, color=ORANGE, x=34, w=356, size=10.5, gap=4):
        for it in items:
            self.c.setFillColor(color); self.c.circle(x + 3, self.y - 7, 2.6, stroke=0, fill=1)
            self.para(it, x=x + 13, w=w - 13, size=size, gap=gap)

    # ---- formes ------------------------------------------------
    def rrect(self, x, y, w, h, color, fill=True, lw=2.2, r=10, ft=0.13):
        c = self.c
        c.setLineWidth(lw); c.setStrokeColor(color)
        if fill: c.setFillColor(tint(color, ft))
        c.roundRect(x, y, w, h, r, stroke=1, fill=1 if fill else 0)

    def card(self, title, body, color, x=28, w=364, tsize=14, bsize=10.5, top=None, advance=True, minh=0, center=False):
        c, pad = self.c, 10
        al = TA_CENTER if center else TA_LEFT
        tp = Paragraph(title, _style('Brush', tsize, color, tsize * 1.2, al))
        bp = Paragraph(body, _style('Kalam', bsize, INK, bsize * 1.4, al))
        _, th = tp.wrap(w - 2 * pad, 2000); _, bh = bp.wrap(w - 2 * pad, 2000)
        h = max(pad + th + 4 + bh + pad, minh)
        t = self.y if top is None else top
        self.rrect(x, t - h, w, h, color)
        tp.drawOn(c, x + pad, t - pad - th)
        bp.drawOn(c, x + pad, t - pad - th - 4 - bh)
        if advance: self.y = t - h - 14
        return h

    def _measure(self, spec, w):
        tp = Paragraph(spec[0], _style('Brush', 14, spec[2], 16.8))
        bp = Paragraph(spec[1], _style('Kalam', 10, INK, 14))
        return 20 + tp.wrap(w - 20, 2000)[1] + 4 + bp.wrap(w - 20, 2000)[1]

    def duo(self, left, right, gap=26):
        """left/right = (titre, corps, couleur). Deux cartes côte à côte avec 'VS' au milieu."""
        w = (364 - gap) / 2
        t = self.y
        h = max(self._measure(left, w), self._measure(right, w))
        self.card(left[0], left[1], left[2], x=28, w=w, top=t, advance=False, minh=h, bsize=10)
        self.card(right[0], right[1], right[2], x=28 + w + gap, w=w, top=t, advance=False, minh=h, bsize=10)
        c = self.c; cx, cy = 28 + w + gap / 2, t - h / 2
        c.setFillColor(WHITE); c.setStrokeColor(GREY); c.setLineWidth(1)
        c.circle(cx, cy, 10, stroke=1, fill=1)
        c.setFillColor(GREY); c.setFont('Kalam', 8); c.drawCentredString(cx, cy - 3, 'VS')
        self.y = t - h - 14

    def postit(self, title, body, x=28, w=364, angle=-1.2, tcolor=RED):
        c = self.c
        tp = Paragraph(title, _style('Brush', 14, tcolor, 17))
        bp = Paragraph(body, _style('Indie', 10.5, HexColor('#4a4a6a'), 14.5))
        _, th = tp.wrap(w - 24, 2000); _, bh = bp.wrap(w - 24, 2000)
        h = 12 + th + 4 + bh + 12
        cx, cy = x + w / 2, self.y - h / 2
        c.saveState(); c.translate(cx, cy); c.rotate(angle)
        c.setFillColor(Color(0, 0, 0, 0.10)); c.rect(-w / 2 + 3, -h / 2 - 3, w, h, stroke=0, fill=1)
        c.setFillColor(YELLOW); c.setStrokeColor(HexColor('#e8d36a')); c.setLineWidth(0.8)
        c.rect(-w / 2, -h / 2, w, h, stroke=1, fill=1)
        tp.drawOn(c, -w / 2 + 12, h / 2 - 12 - th)
        bp.drawOn(c, -w / 2 + 12, h / 2 - 12 - th - 4 - bh)
        c.restoreState()
        self.y -= h + 18

    def arrow(self, x1, y1, x2, y2, color=BLUE, lw=1.8, head=8):
        c = self.c
        ang = math.atan2(y2 - y1, x2 - x1)
        c.setStrokeColor(color); c.setFillColor(color); c.setLineWidth(lw)
        c.line(x1, y1, x2 - head * 0.6 * math.cos(ang), y2 - head * 0.6 * math.sin(ang))
        p = c.beginPath(); p.moveTo(x2, y2)
        for d in (-0.45, 0.45):
            p.lineTo(x2 - head * math.cos(ang + d), y2 - head * math.sin(ang + d))
        p.close(); c.drawPath(p, stroke=0, fill=1)

    def label(self, text, x, y, color=BLUE, size=9, font='Indie', center=True):
        self.c.setFillColor(color); self.c.setFont(font, size)
        (self.c.drawCentredString if center else self.c.drawString)(x, y, text)

    def chip(self, n, x, y, color, r=9):
        c = self.c
        c.setStrokeColor(color); c.setFillColor(tint(color, 0.15)); c.setLineWidth(1.5)
        c.circle(x, y, r, stroke=1, fill=1)
        c.setFillColor(color); c.setFont('Kalam', 10); c.drawCentredString(x, y - 3.5, str(n))

    def stick(self, cx, base, color, s=1.0, smile=True):
        c = self.c
        c.setStrokeColor(color); c.setLineWidth(1.8 * s)
        hy = base + 50 * s
        c.circle(cx, hy, 8 * s, stroke=1, fill=0)
        c.line(cx, hy - 8 * s, cx, base + 22 * s)
        c.line(cx, base + 22 * s, cx - 9 * s, base); c.line(cx, base + 22 * s, cx + 9 * s, base)
        c.line(cx, base + 38 * s, cx - 13 * s, base + 28 * s); c.line(cx, base + 38 * s, cx + 13 * s, base + 28 * s)
        if smile:
            p = c.beginPath(); p.moveTo(cx - 4 * s, hy - 2 * s)
            p.curveTo(cx - 2 * s, hy - 6 * s, cx + 2 * s, hy - 6 * s, cx + 4 * s, hy - 2 * s)
            c.setLineWidth(1.2 * s); c.drawPath(p, stroke=1, fill=0)

    def pills(self, labels, color, x=34, size=9):
        """Rangée d'étiquettes arrondies (retour à la ligne automatique)."""
        c, y, x0 = self.c, self.y, x
        for lb in labels:
            tw = c.stringWidth(lb, 'Kalam', size)
            if x + tw + 16 > 392:
                x = x0; y -= 24
            self.rrect(x, y - 18, tw + 16, 18, color, lw=1.6, r=9)
            c.setFillColor(color); c.setFont('Kalam', size); c.drawString(x + 8, y - 13, lb)
            x += tw + 16 + 8
        self.y = y - 30

    def letter(self, text, title=None, x=28, w=364, tcolor=BLUE, angle=0.8):
        """Feuille de papier blanche légèrement inclinée (lettre, extrait de texte...)."""
        c = self.c
        tp = Paragraph(title, _style('Brush', 13, tcolor, 16)) if title else None
        bp = Paragraph(text, _style('Kalam', 10.5, INK, 15))
        th = tp.wrap(w - 28, 2000)[1] if tp else 0
        bh = bp.wrap(w - 28, 2000)[1]
        h = 14 + th + (4 if tp else 0) + bh + 14
        cx, cy = x + w / 2, self.y - h / 2
        c.saveState(); c.translate(cx, cy); c.rotate(angle)
        c.setFillColor(Color(0, 0, 0, 0.08)); c.rect(-w / 2 + 3, -h / 2 - 3, w, h, stroke=0, fill=1)
        c.setFillColor(WHITE); c.setStrokeColor(HexColor('#c9ced8')); c.setLineWidth(0.9)
        c.rect(-w / 2, -h / 2, w, h, stroke=1, fill=1)
        if tp: tp.drawOn(c, -w / 2 + 14, h / 2 - 14 - th)
        bp.drawOn(c, -w / 2 + 14, h / 2 - 14 - th - (4 if tp else 0) - bh)
        c.restoreState()
        self.y -= h + 16

    def eq3(self, a, b, r, ca, cb, cr, op='+'):
        """Équation visuelle : [a] op [b] = [r]  (chaque terme = liste de 1-2 lignes)."""
        c, bw, bh = self.c, 104, 46
        xs = [28, 28 + bw + 24, 28 + 2 * (bw + 24)]
        top = self.y
        for x, lines, k in zip(xs, (a, b, r), (ca, cb, cr)):
            self.rrect(x, top - bh, bw, bh, k, lw=2, r=9)
            c.setFillColor(k); c.setFont('Kalam', 9)
            y0 = top - bh / 2 + (len(lines) - 1) * 5.5 - 3
            for j, ln in enumerate(lines):
                c.drawCentredString(x + bw / 2, y0 - j * 11, ln)
        c.setFillColor(GREY); c.setFont('Brush', 20)
        c.drawCentredString(xs[0] + bw + 12, top - bh / 2 - 6, op)
        c.drawCentredString(xs[1] + bw + 12, top - bh / 2 - 6, '=')
        self.y = top - bh - 16

    def skip(self, n):
        self.y -= n
