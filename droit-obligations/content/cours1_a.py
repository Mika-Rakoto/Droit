"""Cours 1 (droit des contrats et des obligations) : pages 11 à 15 du PDF."""
from engine.draw import *


def p11(P):
    """Section 3 : Les sources des obligations (acte juridique / fait juridique)."""
    c = P.c
    P.pill('COURS 1 · Chap. I · Section 3')
    P.section(3, 'Les sources des obligations', TEAL)
    P.para(f"Selon l'{blue('article 2 de la LTGO')}, une obligation peut avoir pour source "
           f"{red('un acte juridique')} ou {orange('un fait juridique')}.", gap=16)

    # schéma : une obligation naît d'un acte OU d'un fait
    top = P.y
    P.rrect(125, top - 36, 170, 36, PURPLE)
    c.setFillColor(PURPLE); c.setFont('Brush', 17); c.drawCentredString(210, top - 24, "D'où naît une obligation ?")
    P.arrow(170, top - 38, 112, top - 78, BLUE, 2)
    P.arrow(250, top - 38, 308, top - 78, ORANGE, 2)
    P.label('acte', 128, top - 56, BLUE, 10)
    P.label('fait', 292, top - 56, ORANGE, 10)
    P.y = top - 84

    P.duo(("1 · L'acte juridique", "Manifestation de " + red('volonté') + " destinée à produire des effets juridiques.", BLUE),
          ("2 · Le fait juridique", "Événement ou comportement auquel " + red('la loi') + " attache des conséquences, même non recherchées.", ORANGE))
    P.duo(("Exemple", "Un contrat de vente conclu entre deux commerçants.", BLUE),
          ("Exemple", "Une personne cause un dommage à la marchandise d'autrui par sa faute.", ORANGE))

    # scènes illustrées
    P.subtitle('En images', GREEN, 14)
    base = P.y - 78
    P.stick(62, base, BLUE, 0.85); P.stick(158, base, BLUE, 0.85)
    P.arrow(78, base + 38, 142, base + 38, BLUE, 1.5, 7); P.arrow(142, base + 28, 78, base + 28, BLUE, 1.5, 7)
    P.label('accord', 110, base + 46, BLUE, 9); P.label('vente', 110, base + 14, BLUE, 9)
    P.label('Acte : on le veut', 110, base - 14, BLUE, 9.5)
    c.setStrokeColor(GREY); c.setLineWidth(0.8); c.setDash(3, 3); c.line(210, base - 18, 210, base + 62); c.setDash()
    P.stick(250, base, ORANGE, 0.85, smile=False)
    P.arrow(268, base + 34, 306, base + 34, ORANGE, 1.5, 7)
    P.label('faute', 287, base + 42, ORANGE, 9)
    P.rrect(310, base + 16, 34, 30, ORANGE, lw=1.6, r=4)
    c.setStrokeColor(RED); c.setLineWidth(1.6)
    c.line(318, base + 38, 327, base + 28); c.line(327, base + 28, 322, base + 24); c.line(322, base + 24, 334, base + 18)
    P.arrow(344, base + 31, 372, base + 31, RED, 1.5, 7)
    P.label('réparer ?', 366, base + 14, RED, 9)
    P.label('Fait : ça arrive', 320, base - 14, ORANGE, 9.5)
    P.y = base - 34

    P.card('Pour le fait juridique', "Une " + red('obligation de réparation') + " peut naître " + mark('si les conditions légales de la responsabilité sont réunies') + ".", ORANGE, bsize=10.5)
    P.postit('Astuce', "Acte juridique = on le veut (un accord, un contrat). Fait juridique = ça arrive, et la loi en tire des conséquences.")
    P.para('Référence : Loi n° 66-003 du 2 juillet 1966, articles 1 et 2.', size=9, color=GREY, font='Indie')


def p12(P):
    """Chapitre II, Section 1 : Définition du contrat."""
    c = P.c
    P.pill('COURS 1 · Chap. II · Section 1')
    P.section('II', 'La notion de contrat', TEAL)
    P.card('Définition', "Le contrat est un " + mark(red('accord de volontés')) + " entre deux ou plusieurs personnes, destiné à produire des " + red('effets juridiques') + ".", RED, bsize=11)

    P.para("Il peut :", gap=6)
    top = P.y
    P.rrect(145, top - 30, 130, 30, TEAL)
    c.setFillColor(TEAL); c.setFont('Brush', 17); c.drawCentredString(210, top - 21, 'LE CONTRAT')
    xs = [28, 154, 280]; cols = [GREEN, ORANGE, RED]
    for x, k in zip(xs, cols):
        P.arrow(210, top - 32, x + 56, top - 62, k, 1.6, 7)
    P.y = top - 66
    t = P.y
    P.card('Créer', 'des obligations nouvelles', GREEN, x=28, w=112, top=t, advance=False, minh=64, center=True, bsize=10)
    P.card('Modifier', 'des obligations existantes', ORANGE, x=154, w=112, top=t, advance=False, minh=64, center=True, bsize=10)
    P.card('Y mettre fin', 'aux obligations nées', RED, x=280, w=112, top=t, advance=False, minh=64, center=True, bsize=10)
    P.y = t - 64 - 18

    P.subtitle("L'article 63 de la LTGO distingue", PURPLE, 15)
    P.duo(('Contrat / convention', "Naît de l'" + red('accord des volontés') + " de deux ou plusieurs personnes.", GREEN),
          ('Engagement unilatéral de volonté', "Notion distincte du contrat dans le texte.", ORANGE))

    P.subtitle('Exemple : le ciment', GREEN, 15)
    base = P.y - 92
    P.stick(52, base, BLUE, 1.0); P.stick(368, base, ORANGE, 1.0)
    P.label('Entreprise de', 52, base - 12, BLUE, 8.5); P.label('construction', 52, base - 22, BLUE, 8.5)
    P.label('Fournisseur', 368, base - 12, ORANGE, 9)
    P.rrect(100, base - 6, 220, 84, TEAL, lw=1.8, ft=0.08)
    P.label('On discute :', 210, base + 62, TEAL, 11, 'Brush')
    for i, tx in enumerate(['le prix', 'la quantité', 'le délai de livraison']):
        P.label('· ' + tx, 210, base + 46 - i * 14, INK, 10)
    P.arrow(72, base + 40, 98, base + 40, BLUE, 1.5, 6); P.arrow(348, base + 40, 322, base + 40, ORANGE, 1.5, 6)
    P.y = base - 38
    P.para("Elles acceptent " + red('les mêmes conditions') + " : leur accord peut former un contrat, " + mark('dès lors que les conditions légales de validité sont réunies') + ".", gap=14)
    P.postit('À ne pas oublier', "Un accord de volontés ne suffit pas toujours : la validité du contrat dépend de conditions légales (voir la 2e partie).")
    P.para('Référence : LTGO, article 63.', size=9, color=GREY, font='Indie')


def p13(P):
    """Chapitre II, Section 2 : les éléments essentiels d'un contrat."""
    c = P.c
    P.pill('COURS 1 · Chap. II · Section 2')
    P.section(2, 'Les éléments essentiels', TEAL)
    P.para("Un contrat comporte généralement " + red('cinq éléments') + ".", gap=10)

    cx, cy, R, r = 210, P.y - 135, 100, 31
    cols = [BLUE, GREEN, ORANGE, PURPLE, RED]
    names = [['Les', 'parties'], ['Le', 'consentement'], ["L'objet"], ['But /', 'contrepartie'], ['Les', 'modalités']]
    pts = []
    for i in range(5):
        a = math.radians(90 + 72 * i)
        pts.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    c.setLineWidth(1.4)
    for (x, y), k in zip(pts, cols):
        c.setStrokeColor(k); c.line(cx, cy, x, y)
    c.setStrokeColor(TEAL); c.setFillColor(tint(TEAL, 0.2)); c.setLineWidth(2.2)
    c.circle(cx, cy, 34, stroke=1, fill=1)
    c.setFillColor(TEAL); c.setFont('Brush', 15); c.drawCentredString(cx, cy - 5, 'CONTRAT')
    for i, ((x, y), k, nm) in enumerate(zip(pts, cols, names)):
        c.setStrokeColor(k); c.setFillColor(tint(k, 0.15)); c.setLineWidth(2)
        c.circle(x, y, r, stroke=1, fill=1)
        c.setFillColor(k); c.setFont('Kalam', 8.5)
        y0 = y + (len(nm) - 1) * 5 - 3
        for j, ln in enumerate(nm):
            c.drawCentredString(x, y0 - j * 10, ln)
        P.chip(i + 1, x - r + 2, y + r - 4, k, 8)
    P.y = cy - R - r - 22

    items = [
        ('1 · Les parties contractantes', "Personnes physiques ou morales qui concluent le contrat. " + blue('Ex. :') + " une société commerciale et un fournisseur."),
        ('2 · Le consentement', "Volonté de s'engager, qui respecte les exigences légales."),
        ("3 · L'objet du contrat", "L'opération envisagée et les prestations promises. " + blue('Ex. :') + " la livraison de 500 sacs de ciment."),
        ('4 · La contrepartie ou le but', "Le contrat doit respecter le droit applicable : " + red('licéité') + " de l'opération et, si le régime l'exige, sa " + red('cause') + "."),
        ("5 · Les modalités d'exécution", "Selon les besoins : prix, délai, lieu de livraison, conditions de paiement, autres modalités."),
    ]
    for (t, b), k in zip(items, cols):
        P.card(t, b, k, tsize=13.5, bsize=10)


def p14(P):
    """Chapitre II, Section 3 : les classifications des contrats."""
    c = P.c
    P.pill('COURS 1 · Chap. II · Section 3')
    P.section(3, 'Les classifications des contrats', TEAL)
    P.para("Plusieurs catégories de contrats permettent de comprendre leur fonctionnement juridique.", gap=10)

    P.duo(('Synallagmatique', "Obligations " + red('réciproques') + ". " + blue('Ex. :') + " vente : le vendeur livre, l'acheteur paie.", BLUE),
          ('Unilatéral', "Obligation à la charge d'" + red('une partie') + ", sans engagement réciproque de même nature. " + blue('Ex. :') + " donation.", ORANGE))
    P.para(red('Attention :') + " un contrat unilatéral reste un contrat. Ne pas le confondre avec un " + red('acte unilatéral') + ".", size=9.5, gap=12)

    P.duo(('À titre onéreux', "Chaque partie procure un avantage à l'autre " + red('en contrepartie') + ". " + blue('Ex. :') + " l'entreprise paie un consultant.", GREEN),
          ('À titre gratuit', "Une partie procure un avantage " + red('sans contrepartie') + " équivalente. " + blue('Ex. :') + " donation.", PURPLE))

    P.duo(('Commutatif', "Avantages considérés comme " + red('équivalents') + " à la conclusion du contrat.", RED),
          ('Aléatoire', "Avantages ou pertes dépendent d'un " + red('événement incertain') + ". " + blue('Ex. :') + " certains contrats d'assurance.", TEAL))

    P.duo(('Consensuel', "Se forme en principe par le " + red('seul échange des consentements') + ", sans formalité imposée pour sa validité.", ORANGE),
          ('Solennel', "Exige une " + red('forme particulière') + " prévue par la loi pour être valable.", BLUE))
    P.para("Il existe aussi les " + purple('contrats réels') + " : leur formation exige, selon leur régime juridique, la " + red('remise d\'une chose') + ".", gap=12)
    P.postit('À retenir', "Un écrit n'est pas toujours une condition de validité, mais c'est souvent un moyen essentiel de preuve. Certains contrats exigent toutefois un écrit ou une autre formalité.")


def p15(P):
    """Deuxième partie, chap. I : les quatre conditions de validité et la capacité de contracter."""
    c = P.c
    P.pill('COURS 1 · 2e PARTIE · La formation du contrat')
    P.section(1, 'Les 4 conditions de validité', TEAL)
    P.para("L'" + blue('article 64 de la LTGO') + " énonce quatre conditions essentielles à la formation du contrat.", gap=10)

    top = P.y
    c.setStrokeColor(PURPLE); c.setFillColor(tint(PURPLE, 0.15)); c.setLineWidth(2.2)
    p = c.beginPath(); p.moveTo(40, top - 50); p.lineTo(380, top - 50); p.lineTo(210, top); p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(PURPLE); c.setFont('Brush', 16); c.drawCentredString(210, top - 40, 'CONTRAT VALABLE')
    cols = [BLUE, GREEN, ORANGE, RED]
    labels = [['Capacité', 'de', 'contracter'], ['Volonté', 'des', 'parties'], ['Objet', 'certain'], ['Cause', 'licite']]
    for i, (k, lb) in enumerate(zip(cols, labels)):
        x = 59 + i * 80
        c.setStrokeColor(k); c.setFillColor(tint(k, 0.15)); c.setLineWidth(2)
        c.roundRect(x, top - 190, 62, 130, 6, stroke=1, fill=1)
        P.chip(i + 1, x + 31, top - 76, k, 9)
        c.setFillColor(k); c.setFont('Kalam', 9)
        for j, ln in enumerate(lb):
            c.drawCentredString(x + 31, top - 108 - j * 12, ln)
    c.setStrokeColor(GREY); c.setFillColor(tint(GREY, 0.25)); c.setLineWidth(1.6)
    c.roundRect(40, top - 210, 340, 22, 4, stroke=1, fill=1)
    c.setFillColor(INK); c.setFont('Indie', 9.5); c.drawCentredString(210, top - 203, '+ respect des formes prévues par la loi')
    P.y = top - 232

    P.para("Ces conditions doivent être " + red('examinées avant') + " de conclure qu'un contrat est valable.", gap=14)

    P.subtitle('La capacité de contracter', PURPLE, 16)
    P.card('Définition', "Aptitude juridique d'une personne à " + red('conclure valablement') + " un contrat. " + blue('Art. 65 :') + " toute personne peut contracter si la loi ne la déclare pas incapable. Certaines personnes relèvent de règles de " + red('représentation') + " ou d'" + red('assistance') + ".", GREEN, bsize=10)

    # arbre de décision : le pouvoir d'engager une société
    top = P.y
    P.rrect(60, top - 44, 300, 44, BLUE)
    P.y = top - 8
    P.para("Un commerçant veut vendre des marchandises appartenant à " + red('sa société') + ".", x=70, w=280, size=10, gap=0)
    P.y = top - 44
    P.arrow(210, top - 46, 210, top - 66, GREY, 1.6, 7)
    t2 = top - 68
    P.rrect(80, t2 - 44, 260, 44, ORANGE)
    c.setFillColor(ORANGE); c.setFont('Brush', 14); c.drawCentredString(210, t2 - 19, "A-t-il le pouvoir d'engager la société ?")
    c.setFillColor(INK); c.setFont('Indie', 9); c.drawCentredString(210, t2 - 35, 'Travailler dans l\'entreprise ne suffit pas.')
    t3 = t2 - 44 - 36
    for x in (73, 210, 347):
        P.arrow(210, t2 - 46, x, t3 + 2, GREEN, 1.4, 6)
    bw = 112
    for x, tx in ((73, ['règles de', 'représentation']), (210, ['les', 'statuts']), (347, ['les pouvoirs', 'du signataire'])):
        P.rrect(x - bw / 2, t3 - 38, bw, 38, GREEN, lw=1.8, r=8)
        c.setFillColor(GREEN); c.setFont('Kalam', 9.5)
        c.drawCentredString(x, t3 - 16, tx[0]); c.drawCentredString(x, t3 - 28, tx[1])
    P.label('à vérifier', 222, t3 + 18, GREEN, 9, center=False)
    P.y = t3 - 56
    P.para('Référence : LTGO, articles 64 à 66.', size=9, color=GREY, font='Indie')


PAGES = [p11, p12, p13, p14, p15]
