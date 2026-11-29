"""Cours 1 : pages 27 à 33 (4e partie : les clauses du contrat ; 5e partie : effets et inexécution)."""
from engine.draw import *
from content.cours1_d import _box


def _clause(P, n, title, body, color, ex=None, size=10):
    """Une clause : pastille numérotée + titre + texte, exemple optionnel sur feuille blanche."""
    c = P.c
    top = P.y
    P.chip(n, 40, top - 9, color, 10)
    c.setFillColor(color); c.setFont('Brush', 15); c.drawString(58, top - 14, title)
    P.y = top - 22
    P.para(body, x=58, w=334, size=size, gap=4)
    if ex:
        P.letter(ex, x=58, w=334, angle=-0.4)
    else:
        P.skip(4)


def _vflow(P, steps, x=92, bw=236, bh=34, gap=18, size=13):
    """Suite verticale de boîtes reliées par des flèches. steps = [(texte, couleur)]."""
    c = P.c
    for i, (tx, k) in enumerate(steps):
        top = P.y
        P.rrect(x, top - bh, bw, bh, k, lw=2.2, r=10)
        p = Paragraph(tx, ParagraphStyle('t', fontName='Brush', fontSize=size, leading=size + 1, textColor=k, alignment=TA_CENTER))
        _, ph = p.wrap(bw - 14, 200)
        p.drawOn(c, x + 7, top - bh / 2 - ph / 2)
        P.y = top - bh
        if i < len(steps) - 1:
            P.arrow(x + bw / 2, P.y - 2, x + bw / 2, P.y - gap + 3, k, 2, 7)
            P.y -= gap


def p27(P):
    """Chap. I, sections 1 à 4 : identification, objet, prix, paiement."""
    P.pill('COURS 1 · 4e PARTIE · Les clauses du contrat')
    P.section('I', "La structure d'un contrat", TEAL)
    _clause(P, 1, "Les clauses d'identification", "Elles permettent d'" + red('identifier les parties') + " :", BLUE)
    P.pills(['nom ou dénomination sociale', 'adresse', "informations d'identification", 'qualité du signataire', 'pouvoirs de représentation'], BLUE, x=58)
    P.para("Pour une " + red('société') + " : vérifier l'" + mark('immatriculation') + " et les " + mark('pouvoirs de la personne qui signe') + ".", x=58, w=334, size=10, gap=10)
    _clause(P, 2, "La clause d'objet", "Elle décrit " + red('précisément') + " ce que les parties veulent réaliser. Une clause imprécise provoque des désaccords sur ce qui devait être livré ou exécuté.", GREEN,
            "« Le présent contrat a pour objet la fourniture de " + mark('500 sacs de ciment de 50 kilogrammes') + " chacun, conformément aux caractéristiques convenues entre les parties. »")
    _clause(P, 3, 'La clause de prix', "Elle indique le " + red('montant à payer') + " et son mode de calcul :", ORANGE)
    P.pills(['prix unitaire', 'prix total', 'monnaie', 'taxes', 'révisions de prix', 'frais supplémentaires'], ORANGE, x=58)
    P.eq3(['32 000 Ar', 'par sac'], ['500', 'sacs'], ['16 000 000 Ar', 'hors frais prévus'], ORANGE, BLUE, GREEN, op='x')
    _clause(P, 4, 'La clause de paiement', "Elle fixe les " + red('modalités de règlement') + " : comptant, acompte, échéances, mode de paiement, documents nécessaires.", PURPLE,
            "« L'acheteur versera un " + mark('acompte de 30 %') + " à la commande et règlera le " + mark('solde après livraison') + ". »")


def p28(P):
    """Sections 5 à 8 : délai, livraison, confidentialité, responsabilité."""
    c = P.c
    P.pill('COURS 1 · 4e PARTIE · Chap. I · Sections 5 à 8')
    P.section('I', 'Délais, livraison, secret...', TEAL)
    _clause(P, 5, 'La clause de délai', "Elle fixe la " + red('date ou la période') + " d'exécution d'une obligation.", RED,
            "« Le fournisseur s'engage à livrer les marchandises " + mark('au plus tard le 15 novembre 2026') + ". »")
    # frise du délai
    top = P.y - 10
    c.setStrokeColor(INK); c.setLineWidth(1.6); c.line(58, top, 380, top)
    for x, t, k in [(70, 'commande', BLUE), (230, '15 nov. 2026', GREEN), (350, 'retard ?', RED)]:
        c.setFillColor(k); c.circle(x, top, 5, stroke=0, fill=1); P.label(t, x, top + 9, k, 10, 'Brush')
    c.setFillColor(tint(RED, 0.15)); c.rect(232, top - 4, 148, 8, stroke=0, fill=1)
    P.y = top - 18
    P.para("Préciser : le délai est-il " + red('impératif') + " ? Quelles circonstances justifient une adaptation ? Quelles " + red('conséquences') + " en cas de retard ?", x=58, w=334, size=10, gap=10)

    _clause(P, 6, 'Livraison et réception', "Lieu de livraison, modalités de transport, " + red('procédure de vérification') + " des marchandises.", GREEN,
            "« La livraison aura lieu dans les locaux de l'acheteur à Toliara. Un " + mark('bon de livraison') + " sera établi. L'acheteur pourra vérifier la " + mark('quantité et l\'état apparent') + " des biens. »")
    _clause(P, 7, 'La clause de confidentialité', "Elle impose de " + red('protéger certaines informations') + " échangées. À préciser :", PURPLE)
    P.pills(['informations concernées', 'personnes autorisées', 'durée', 'exceptions légales'], PURPLE, x=58)
    _clause(P, 8, 'La clause de responsabilité', "Elle précise les conséquences de certains manquements, " + red('dans les limites autorisées par la loi') + ".", ORANGE)
    P.postit('Attention', "Respecter les règles impératives et les interdictions : certains droits ne peuvent pas être écartés par une clause du contrat.", x=58, w=334)


def p29(P):
    """Sections 9 à 12 : clause pénale, force majeure, différends, résiliation."""
    c = P.c
    P.pill('COURS 1 · 4e PARTIE · Chap. I · Sections 9 à 12')
    P.section('I', 'Les clauses de protection', TEAL)
    _clause(P, 9, 'La clause pénale', "Elle prévoit " + red('à l\'avance') + " une somme ou une sanction déterminée en cas d'" + red('inexécution ou de retard') + ".", RED,
            "« En cas de retard imputable au fournisseur, une pénalité de " + mark('0,5 % par semaine de retard') + " du montant des marchandises livrées en retard, dans la limite prévue au contrat et sous réserve des dispositions légales. »")
    P.para(col('Illustration du calcul', ORANGE) + " (16 000 000 Ar livrés avec 2 semaines de retard) :", x=58, w=334, size=10, gap=4)
    P.eq3(['0,5 % x 16 M Ar', '= 80 000 Ar / sem.'], ['2 semaines', 'de retard'], ['160 000 Ar', 'de pénalité'], ORANGE, BLUE, RED, op='x')
    P.para("À rédiger avec " + red('prudence') + " : validité et effets dépendent du régime applicable.", x=58, w=334, size=10, gap=10)

    _clause(P, 10, 'La force majeure', "Événements qui peuvent " + red('empêcher l\'exécution') + ". Simple mention d'un événement " + red('ne suffit pas toujours') + " à libérer une partie. Préciser :", PURPLE)
    P.pills(["obligation d'information", 'limitation du dommage', 'effets sur les délais', 'poursuite du contrat'], PURPLE, x=58)
    _clause(P, 11, 'Règlement des différends', "Règlement " + green('amiable') + ", " + green('médiation') + ", clause attributive de juridiction, " + green('clause compromissoire') + " (arbitrage) : toutes doivent respecter les règles applicables.", GREEN)
    _clause(P, 12, 'La clause de résiliation', "Fin du contrat " + red('avant le terme') + " (si le régime le permet) : notification, délai de régularisation, conséquences financières.", BLUE)
    P.postit('Ne pas confondre', "Résiliation, résolution et autres causes d'extinction du contrat ont chacune leur propre régime juridique.", x=58, w=334, angle=1)


def p30(P):
    """Chap. II : rédiger un contrat simple + schéma n° 2."""
    c = P.c
    P.pill('COURS 1 · 4e PARTIE · Chap. II · Rédiger un contrat simple')
    P.section('II', 'Rédiger un contrat simple', TEAL)
    P.para("Exemple : un " + blue('commerçant') + " achète des marchandises à un " + orange('fournisseur') + ". Le contrat répond à " + red('six questions') + " :", gap=8)
    qs = [('Qui contracte ?', BLUE), ("Qu'est-ce qui est fourni ?", GREEN), ('Quel est le prix ?', ORANGE),
          ('Quand et où exécuter ?', PURPLE), ('Comment payer ?', TEAL), ('Et si un engagement', RED)]
    top = P.y
    for i, (q, k) in enumerate(qs):
        x = 28 + (i % 3) * 124; y = top - (i // 3) * 46
        P.rrect(x, y - 38, 116, 38, k, lw=1.8, r=9)
        P.chip(i + 1, x + 4, y - 4, k, 8)
        c.setFillColor(k); c.setFont('Kalam', 9.5)
        c.drawCentredString(x + 60, y - 23 if i < 5 else y - 17, q)
        if i == 5: c.drawCentredString(x + 60, y - 29, "n'est pas respecté ?")
    P.y = top - 104

    P.subtitle('Schéma n° 2 : les éléments d\'un contrat', PURPLE, 15)
    top = P.y
    _box(P, 150, top, 120, 32, 'CONTRAT', TEAL, 15)
    for i, (t, k) in enumerate([('PARTIES', BLUE), ('OBJET', GREEN), ('PRIX', ORANGE)]):
        x = 40 + i * 124
        P.arrow(210, top - 34, x + 50, top - 58, k, 1.6, 7)
        _box(P, x, top - 60, 100, 28, t, k, 12)
        P.arrow(x + 50, top - 90, 210, top - 112, k, 1.4, 6)
    _box(P, 110, top - 114, 200, 30, "MODALITÉS D'EXÉCUTION", PURPLE, 13)
    for i, (t, k) in enumerate([('DÉLAIS', RED), ('PAIEMENT', TEAL), ('LIVRAISON', GREEN)]):
        x = 40 + i * 124
        P.arrow(210, top - 146, x + 50, top - 166, k, 1.4, 6)
        _box(P, x, top - 168, 100, 26, t, k, 11)
    P.arrow(210, top - 196, 210, top - 214, INK, 1.6, 7)
    _box(P, 110, top - 216, 200, 28, 'CLAUSES PARTICULIÈRES', ORANGE, 12)
    P.arrow(210, top - 246, 210, top - 264, INK, 1.6, 7)
    _box(P, 90, top - 266, 240, 38, 'SIGNATURES ET FORMALITÉS', RED, 12, 'si elles sont requises')
    P.y = top - 318
    P.postit('Attention', "Ce schéma montre la structure pratique d'un contrat. Tous ces éléments n'ont pas le même statut : certains sont des conditions de validité, d'autres des modalités utiles à la bonne exécution.")


def p31(P):
    """5e partie, chap. I : les effets du contrat."""
    c = P.c
    P.pill("COURS 1 · 5e PARTIE · Les effets du contrat et l'inexécution")
    P.section('I', 'Les effets du contrat', TEAL)
    P.subtitle('1 · La force obligatoire', PURPLE, 16)
    P.letter("« Le contrat légalement formé " + mark("s'impose aux parties au même titre que la loi") + ". » Les parties doivent l'exécuter de " + red('bonne foi') + ", dans le sens qu'elles ont entendu lui donner.",
             title='Article 123 de la LTGO', tcolor=RED, angle=-0.5)
    # balance contrat = loi
    top = P.y
    cx = 210
    c.setStrokeColor(INK); c.setLineWidth(2); c.line(cx, top - 80, cx, top - 10); c.line(cx - 30, top - 80, cx + 30, top - 80)
    c.line(cx - 110, top - 18, cx + 110, top - 18)
    for sx, t, k in [(cx - 110, 'CONTRAT', BLUE), (cx + 110, 'LOI', RED)]:
        c.setLineWidth(1); c.line(sx, top - 18, sx - 22, top - 44); c.line(sx, top - 18, sx + 22, top - 44)
        P.rrect(sx - 40, top - 64, 80, 22, k, lw=1.8, r=8)
        c.setFillColor(k); c.setFont('Brush', 13); c.drawCentredString(sx, top - 58, t)
    P.label('même force', cx, top - 4, RED, 12, 'Brush')
    P.y = top - 96
    P.duo(('Exemple', "Un acheteur ne peut pas refuser de payer le prix " + red('parce qu\'il a trouvé moins cher') + " ailleurs : il ne peut pas changer d'avis arbitrairement.", ORANGE),
          ('Nuance', "Certaines " + green('règles légales') + " permettent, dans certaines circonstances, de modifier le contrat ou d'y mettre fin.", GREEN))

    P.subtitle('2 · La bonne foi', PURPLE, 16)
    P.pills(['ne pas tromper volontairement son partenaire', 'respecter les engagements pris', 'agir conformément à la loi'], GREEN)

    P.subtitle("3 · L'effet relatif du contrat", PURPLE, 16)
    top = P.y
    P.rrect(28, top - 70, 220, 70, BLUE, lw=2.2, r=35, ft=0.1)
    P.stick(88, top - 62, BLUE, 0.85); P.stick(188, top - 62, BLUE, 0.85)
    P.label('les parties', 138, top - 14, BLUE, 11, 'Brush')
    P.stick(330, top - 62, GREY, 0.85, smile=False)
    P.label('le tiers', 330, top - 74, GREY, 10, 'Brush')
    c.setStrokeColor(RED); c.setLineWidth(2.4); c.line(262, top - 20, 292, top - 50); c.line(262, top - 50, 292, top - 20)
    P.y = top - 90
    P.para("Le contrat organise les droits et obligations " + red('des parties') + ". Un tiers ne devient pas automatiquement débiteur. Exceptions à étudier : " + mark('la représentation') + " et " + mark('la stipulation pour autrui') + ".", size=10, gap=4)


def p32(P):
    """5e partie, chap. II : l'inexécution et ses conséquences."""
    c = P.c
    P.pill("COURS 1 · 5e PARTIE · Chap. II · L'inexécution du contrat")
    P.section('II', "L'inexécution du contrat", TEAL)
    P.card('1 · La notion', "Ne pas respecter une obligation contractuelle, l'exécuter " + red('tardivement') + " ou de manière " + red('non conforme') + ".", RED)
    top = P.y
    for i, (t, n, k) in enumerate([('Pas livré', 'le fournisseur', ORANGE), ('Pas payé', "l'acheteur", BLUE), ('Non conforme', 'le prestataire', PURPLE)]):
        _box(P, 28 + i * 124, top, 116, 44, t, k, 13, n)
    P.y = top - 58

    P.subtitle('2 · Les conséquences possibles', PURPLE, 16)
    P.para("Selon la nature du manquement et les conditions prévues par la loi :", size=10, gap=8)
    items = [
        ("L'exécution", "Le créancier demande que l'obligation " + red('soit exécutée') + ". Ex. : l'acheteur réclame la livraison.", GREEN),
        ('Résolution / résiliation', "Le contrat " + red('prend fin') + " en raison de l'inexécution : examiner la loi, les clauses et les formalités.", RED),
        ('Dommages-intérêts', "Réparation du " + red('préjudice') + " si la responsabilité est établie. Ex. : retard de livraison qui cause un dommage démontrable.", ORANGE),
        ("Exception d'inexécution", "Une partie " + red('suspend sa propre prestation') + " tant que l'autre n'exécute pas. " + mark("Pas automatique") + ".", BLUE),
    ]
    w = 177
    for i in range(0, 4, 2):
        top = P.y
        h = max(P._measure((a, b, k), w) for a, b, k in items[i:i + 2])
        for j, (a, b, k) in enumerate(items[i:i + 2]):
            P.card(a, b, k, x=28 + j * (w + 10), w=w, top=top, advance=False, minh=h, bsize=10)
            P.chip(i + j + 1, 28 + j * (w + 10) + w - 12, top - 12, k, 8)
        P.y = top - h - 10
    P.skip(4)
    P.duo(('Préjudice réparé si...', "1) responsabilité établie<br/>2) préjudice prouvé<br/>3) " + red('lien') + " entre le manquement et le dommage", ORANGE),
          ('Référence', "LTGO : dispositions sur les " + blue('effets des contrats') + ", leur " + blue('inexécution') + " et la " + blue('responsabilité contractuelle') + ".", BLUE))


def p33(P):
    """Schéma n° 3 : le mécanisme de l'inexécution."""
    c = P.c
    P.pill('COURS 1 · SCHÉMA N° 3 · à reproduire au tableau')
    P.section(3, "Le mécanisme de l'inexécution", TEAL)
    _vflow(P, [('CONTRAT VALABLE', TEAL), ('OBLIGATION À EXÉCUTER', BLUE), ('INEXÉCUTION CONSTATÉE', RED),
               ('EXAMEN DU CONTRAT ET DE LA LOI', PURPLE)], x=82, bw=256, bh=48, gap=34, size=15)
    top = P.y
    P.arrow(170, top - 2, 108, top - 30, GREEN, 2, 8); P.arrow(250, top - 2, 312, top - 30, ORANGE, 2, 8)
    _box(P, 28, top - 32, 160, 44, 'EXÉCUTION DEMANDÉE', GREEN, 12)
    _box(P, 232, top - 32, 160, 44, 'FIN DU CONTRAT', ORANGE, 13, 'si les conditions sont réunies')
    P.arrow(108, top - 78, 108, top - 100, GREEN, 1.8, 7); P.arrow(312, top - 78, 312, top - 100, ORANGE, 1.8, 7)
    _box(P, 28, top - 102, 160, 52, 'RÉPARATION', RED, 13, 'éventuelle, si préjudice établi')
    _box(P, 232, top - 102, 160, 52, 'CONSÉQUENCES', PURPLE, 13, 'juridiques')
    P.y = top - 190
    P.postit('Réflexe', "Toujours partir du contrat valable et de l'obligation précise : on ne parle d'inexécution qu'après avoir identifié ce que le débiteur devait faire.")


PAGES = [p27, p28, p29, p30, p31, p32, p33]
