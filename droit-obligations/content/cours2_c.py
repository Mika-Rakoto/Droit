"""Cours 2 : pages 59 à 63 (3e partie : le fonds de commerce)."""
from engine.draw import *
from content.cours1_d import _box
from content.cours1_f import _questions, _corrige, _fondement


def _shop(P, x0, top, label='BOUTIQUE', w=120):
    """Petite boutique dessinée (toit, vitrines, porte, enseigne)."""
    c = P.c
    h = 80
    P.rrect(x0, top - h - 22, w, h, ORANGE, lw=2, r=4, ft=0.1)
    p = c.beginPath(); p.moveTo(x0 - 6, top - 22); p.lineTo(x0 + w / 2, top + 4); p.lineTo(x0 + w + 6, top - 22); p.close()
    c.setFillColor(tint(RED, 0.3)); c.setStrokeColor(RED); c.setLineWidth(2); c.drawPath(p, stroke=1, fill=1)
    P.rrect(x0 + w / 2 - 14, top - h - 22, 28, 42, BLUE, lw=1.6, r=3, ft=0.15)
    P.rrect(x0 + 10, top - 70, 24, 22, BLUE, lw=1.4, r=2, ft=0.1)
    P.rrect(x0 + w - 34, top - 70, 24, 22, BLUE, lw=1.4, r=2, ft=0.1)
    P.rrect(x0 + 14, top - 42, w - 28, 14, PURPLE, lw=1.2, r=3, ft=0.2)
    P.label(label, x0 + w / 2, top - 39, PURPLE, 8.5, 'Kalam')


def p59(P):
    c = P.c
    P.pill('COURS 2 · 3e PARTIE · Le fonds de commerce')
    P.section('I', 'Le fonds de commerce', TEAL)
    P.card('1 · Définition', "Ensemble d'" + red("éléments affectés à l'exploitation") + " d'une activité commerciale, qui permet d'" + red('attirer et de conserver une clientèle') + ".", BLUE)
    P.letter("La " + mark('loi n° 2003-038 du 3 septembre 2004') + " organise sa composition, ses modes d'exploitation, sa cession et son nantissement. Elle a été modifiée par la " + mark('loi n° 2014-015') + ".",
             title='Le texte de référence à Madagascar', tcolor=RED, angle=-0.4)
    # boutique avec étiquettes
    top = P.y - 10
    _shop(P, 150, top, 'MODE TOLIARA')
    tags = [(48, top - 10, 'clientèle', GREEN, 150, top - 50), (48, top - 50, 'nom commercial', GREEN, 150, top - 60),
            (372, top - 4, 'enseigne', PURPLE, 260, top - 36), (372, top - 50, 'matériel', ORANGE, 272, top - 62),
            (372, top - 92, 'marchandises', ORANGE, 272, top - 88)]
    for x, y, t, k, ax, ay in tags:
        tw = c.stringWidth(t, 'Kalam', 9) + 14
        P.rrect(x - tw / 2, y - 9, tw, 18, k, lw=1.5, r=9)
        c.setFillColor(k); c.setFont('Kalam', 9); c.drawCentredString(x, y - 4, t)
        sx = x + tw / 2 if x < 210 else x - tw / 2
        P.arrow(sx + (3 if x < 210 else -3), y, ax, ay, k, 1.2, 6)
    P.y = top - 118
    P.para("L'ensemble des éléments juridiquement concernés peut constituer un " + red('fonds de commerce') + ".", size=10, gap=10)
    P.subtitle('Ne pas confondre le fonds avec...', RED, 15)
    top = P.y
    _box(P, 140, top, 140, 40, 'FONDS', BLUE, 15, 'de commerce')
    _box(P, 28, top - 56, 130, 40, 'la SOCIÉTÉ', PURPLE, 13, 'elle-même')
    _box(P, 262, top - 56, 130, 40, "l'IMMEUBLE", ORANGE, 13, 'les murs du local')
    for x in (130, 290):
        c.setStrokeColor(RED); c.setLineWidth(2.2)
        mx = (x + 210) / 2
        c.line(mx - 7, top - 44, mx + 7, top - 30); c.line(mx - 7, top - 30, mx + 7, top - 44)
    P.y = top - 110


def p60(P):
    c = P.c
    P.pill('COURS 2 · 3e PARTIE · Chap. I · Sections 2 à 4')
    P.section('I', 'Les éléments du fonds', TEAL)
    P.duo(('Éléments incorporels', "Pas d'existence matérielle, mais une " + red('valeur économique') + " :<br/>&bull; la " + red('clientèle') + " (élément central)<br/>&bull; le nom commercial<br/>&bull; l'enseigne<br/>&bull; certains droits de propriété intellectuelle<br/>&bull; le droit au bail (selon la loi)", PURPLE),
          ('Éléments corporels', "Biens " + red('matériels') + " affectés à l'exploitation :<br/>&bull; matériel professionnel<br/>&bull; équipements<br/>&bull; outillage<br/>&bull; mobilier<br/>&bull; marchandises et stocks (selon les règles et l'opération)", ORANGE))
    P.subtitle('Schéma n° 4 : la composition du fonds', PURPLE, 15)
    top = P.y
    _box(P, 120, top, 180, 34, 'FONDS DE COMMERCE', BLUE, 15)
    P.arrow(170, top - 36, 110, top - 62, PURPLE, 1.8, 7); P.arrow(250, top - 36, 310, top - 62, ORANGE, 1.8, 7)
    _box(P, 28, top - 64, 164, 30, 'INCORPORELS', PURPLE, 14)
    _box(P, 228, top - 64, 164, 30, 'CORPORELS', ORANGE, 14)
    for col_x, items, k in [(36, ['clientèle', 'nom commercial', 'enseigne', 'droit au bail', 'droits de propriété intellectuelle'], PURPLE),
                            (236, ['matériel', 'mobilier', 'équipements', 'stocks selon le cas'], ORANGE)]:
        y = top - 108
        for it in items:
            c.setFillColor(k); c.circle(col_x + 4, y + 3, 2.6, stroke=0, fill=1)
            c.setFillColor(INK); c.setFont('Kalam', 10); c.drawString(col_x + 14, y, it)
            y -= 17
    P.y = top - 200
    P.subtitle("4 · Ce qui n'est PAS dans le fonds", RED, 15)
    P.para("Le fonds n'est pas tout le " + red('patrimoine') + " du commerçant :", size=10.5, gap=4)
    P.pills(['dettes personnelles du propriétaire', "biens sans rapport avec l'exploitation", 'murs du local commercial'], RED)
    P.postit('Astuce', "Incorporel = ce qu'on ne peut pas toucher (clientèle, nom, enseigne). Corporel = ce qu'on peut toucher (matériel, mobilier, stocks).", angle=1)


def p61(P):
    c = P.c
    P.pill("COURS 2 · 3e PARTIE · Chap. II · Exploiter et céder le fonds")
    P.section('II', 'Exploiter le fonds', TEAL)
    P.card('1 · Exploitation directe', "Le commerçant exploite " + red('lui-même') + " son fonds : clientèle, achats, ventes, gestion. Ex. : une personne ouvre une épicerie et la gère elle-même.", GREEN, bsize=10)
    P.card('2 · La location-gérance', "Le propriétaire " + red("confie l'exploitation") + " du fonds à une autre personne, dans les conditions de la loi. Le locataire-gérant exploite et assume les obligations liées à son activité.", BLUE, bsize=10)
    base = P.y - 80
    P.stick(60, base, PURPLE); P.stick(360, base, BLUE)
    P.label('propriétaire', 60, base - 12, PURPLE, 10, 'Brush'); P.label('du fonds', 60, base - 24, PURPLE, 9)
    P.label('locataire-gérant', 360, base - 12, BLUE, 10, 'Brush')
    P.arrow(100, base + 50, 320, base + 50, PURPLE, 1.8, 8); P.label("confie l'exploitation du restaurant", 210, base + 56, PURPLE, 9.5)
    P.arrow(320, base + 22, 100, base + 22, BLUE, 1.8, 8); P.label('verse une redevance', 210, base + 28, BLUE, 9.5)
    P.y = base - 38
    P.duo(('Location-gérance', "On confie l'" + red('exploitation du fonds') + " (clientèle, enseigne, matériel...).", BLUE),
          ('Location du local', "On loue seulement des " + red('murs') + " : c'est un bail, pas une location-gérance.", ORANGE))
    P.section(3, 'La cession du fonds', TEAL)
    P.para("Le propriétaire " + red('transfère') + " son fonds à un acquéreur (vendre son activité / reprendre un commerce existant).", size=10.5, gap=6)
    P.para("La loi n° 2003-038 encadre :", size=10, gap=4)
    P.pills(["rédaction de l'acte", 'publicité', 'information des tiers', 'garanties'], PURPLE)
    P.para("La loi n° 2014-015 a notamment modifié les règles du " + red('nantissement') + ".", size=10, gap=4)


def p62(P):
    c = P.c
    P.pill('COURS 2 · 3e PARTIE · Chap. II · Sections 4 et 5')
    P.section(4, 'Avant d\'acheter : vérifier', TEAL)
    checks = [("l'identité du vendeur et ses droits sur le fonds", BLUE), ("l'existence et la valeur de la clientèle", GREEN),
              ('la situation du bail commercial', ORANGE), ('la composition du fonds', PURPLE), ("les contrats nécessaires à l'exploitation", TEAL),
              ('les inscriptions et sûretés éventuelles', RED), ('les obligations de rédaction et de publicité', BLUE), ('les conséquences fiscales et financières', GREEN)]
    for i, (t, k) in enumerate(checks):
        top = P.y
        P.rrect(34, top - 16, 16, 16, k, lw=1.6, r=3, ft=0.05)
        c.setStrokeColor(k); c.setLineWidth(2)
        c.line(37, top - 8, 41, top - 13); c.line(41, top - 13, 48, top - 2)
        P.para(f"{i + 1}. " + t, x=60, w=332, size=10.5, gap=2)
        P.y = min(P.y, top - 20) - 4
    P.skip(4)
    P.postit("Le piège", "Un commerçant achète une boutique en pensant acquérir le local, le matériel et la clientèle. Surprise : le vendeur ne possède pas les murs, et le bail ne peut pas être transféré comme prévu. D'où l'importance de distinguer fonds, local et droits associés.", angle=-1)
    P.section(5, 'Le nantissement', TEAL)
    P.card('Définition', "Une " + red('sûreté') + " : certains éléments du fonds sont affectés à la " + red("garantie d'une dette") + ", sous les conditions de la loi.", PURPLE, bsize=10)
    top = P.y
    _box(P, 28, top, 120, 44, 'COMMERÇANT', BLUE, 13, 'emprunte')
    _box(P, 272, top, 120, 44, 'BANQUE', GREEN, 14, 'prête')
    P.arrow(270, top - 14, 152, top - 14, GREEN, 1.6, 7); P.label('prêt', 210, top - 9, GREEN, 10, 'Brush')
    P.arrow(152, top - 32, 270, top - 32, BLUE, 1.6, 7); P.label('nantissement du fonds', 210, top - 27, BLUE, 9)
    P.y = top - 58
    P.card('Attention', "La banque " + red("ne devient pas immédiatement propriétaire") + " du fonds : elle obtient des droits de garantie dont l'exercice dépend des règles applicables.", RED, bsize=10)


def p63(P):
    c = P.c
    P.pill('COURS 2 · 3e PARTIE · Cas pratique (fictif)')
    P.section('?', "La vente d'une boutique", TEAL)
    P.letter("Mme R. exploite une boutique à " + mark('Toliara') + " depuis 5 ans. Elle veut vendre son fonds à M. S. pour " + red('35 000 000 ariary') + " : clientèle, enseigne, matériel et certains stocks. Le " + red('local est loué') + ". M. S. demande s'il devient propriétaire du local et si toutes les dettes de Mme R. lui seront transférées.",
             title='Énoncé', tcolor=BLUE, angle=-0.4)
    top = P.y
    P.stick(60, top - 70, PURPLE); P.label('Mme R.', 60, top - 82, PURPLE, 10, 'Brush')
    P.stick(360, top - 70, BLUE); P.label('M. S.', 360, top - 82, BLUE, 10, 'Brush')
    P.arrow(96, top - 30, 324, top - 30, PURPLE, 1.8, 8); P.label('le fonds (35 M Ar)', 210, top - 24, PURPLE, 10, 'Brush')
    P.label('le local ?  les dettes ?', 210, top - 52, RED, 11, 'Brush')
    P.y = top - 98
    _questions(P, ["Qu'est-ce qui est vendu ?", 'Le local fait-il nécessairement partie du fonds ?',
                   'Les dettes personnelles de Mme R. sont-elles automatiquement transférées ?', 'Quelles vérifications faut-il effectuer ?'])
    _corrige(P, [
        ('Ce qui est vendu', "Les éléments du fonds " + red("définis dans l'acte") + ", conformément à la loi."),
        ('Le local', red('Non') + " : il appartient au propriétaire immobilier ; fonds et murs sont distincts."),
        ('Les dettes', red('Non, pas automatiquement') + " : examiner les règles applicables et les engagements concernés."),
        ('Les vérifications', "Composition du fonds, situation du bail, inscriptions éventuelles, formalités de cession, conséquences de l'opération."),
    ])
    _fondement(P, "loi n° 2003-038 du 3 septembre 2004 sur le fonds de commerce, modifiée notamment par la loi n° 2014-015.")


PAGES = [p59, p60, p61, p62, p63]
