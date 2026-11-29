"""Cours 1 : pages 21 à 26 (3e partie : les principaux contrats d'affaires)."""
from engine.draw import *


def _box(P, x, top, w, h, title, color, size=12, note=None):
    """Petite boîte avec titre centré (et note optionnelle en dessous dans la boîte)."""
    c = P.c
    P.rrect(x, top - h, w, h, color, lw=2, r=9)
    c.setFillColor(color); c.setFont('Brush', size)
    ty = top - h / 2 - size / 3 + (6 if note else 0)
    c.drawCentredString(x + w / 2, ty, title)
    if note:
        c.setFillColor(INK); c.setFont('Indie', 8.5)
        c.drawCentredString(x + w / 2, ty - 13, note)


def p21(P):
    """Chap. I, section 1 : le contrat de vente."""
    c = P.c
    P.pill("COURS 1 · 3e PARTIE · Les principaux contrats d'affaires")
    P.section('I', 'Le contrat de vente', TEAL)
    P.para(col('Chapitre I : les contrats liés à la circulation des biens', PURPLE), size=11, gap=8)

    P.card('1 · Définition', "Contrat par lequel un " + red('vendeur') + " s'engage à " + red('transférer un bien') + " à un " + blue('acheteur') + ", qui s'engage à " + blue('payer le prix') + " convenu.", BLUE)
    P.para("Son régime dépend notamment de la " + mark('nature du bien') + ", de la " + mark('qualité des parties') + " et de la " + mark('réglementation applicable') + ".", size=10, gap=10)

    # schéma vendeur <-> acheteur
    base = P.y - 84
    P.stick(60, base, RED, 1.0); P.stick(360, base, BLUE, 1.0)
    P.label('VENDEUR', 60, base - 13, RED, 10, 'Brush'); P.label('ACHETEUR', 360, base - 13, BLUE, 10, 'Brush')
    P.arrow(100, base + 52, 320, base + 52, RED, 2, 9)
    P.label('le bien', 210, base + 58, RED, 11, 'Brush')
    P.arrow(320, base + 22, 100, base + 22, BLUE, 2, 9)
    P.label('le prix', 210, base + 28, BLUE, 11, 'Brush')
    P.y = base - 30

    P.duo(("2 · Obligations du vendeur", "&bull; " + red('délivrer') + " le bien convenu<br/>&bull; respecter les " + red('caractéristiques') + " convenues<br/>&bull; respecter les " + red('garanties') + " légales ou contractuelles", RED),
          ("3 · Obligations de l'acheteur", "&bull; " + blue('payer le prix') + " selon les modalités convenues<br/>&bull; " + blue('prendre livraison') + " dans les conditions prévues<br/>&bull; respecter les autres obligations du contrat", BLUE))

    P.subtitle('4 · Exemple pratique', ORANGE, 15)
    P.letter("Une société de " + mark('Toliara') + " achète " + mark('300 sacs de riz') + " à un grossiste pour " + mark('12 000 000 ariary') + ". Le contrat doit préciser : quantité, qualité du riz, prix, lieu et date de livraison.",
             title='Le cas', tcolor=ORANGE, angle=-0.6)
    # sacs : 300 commandés / 200 livrés
    top = P.y
    for i in range(3):
        k = GREEN if i < 2 else RED
        x = 70 + i * 52
        P.rrect(x, top - 40, 38, 40, k, lw=1.8, r=12, ft=0.18 if i < 2 else 0.05)
        c.setFillColor(k); c.setFont('Kalam', 8.5); c.drawCentredString(x + 19, top - 24, '100')
    P.label('commandés : 300', 145, top - 54, INK, 9.5)
    P.arrow(236, top - 20, 276, top - 20, RED, 1.8, 8)
    P.label('livrés : 200 seulement', 335, top - 18, RED, 10, 'Brush')
    P.label('manque 100 sacs', 335, top - 32, RED, 9)
    P.y = top - 70
    P.postit('Que faire ?', "Examiner les " + "stipulations du contrat" + " et les règles applicables afin de déterminer les droits de l'acheteur.")


def p22(P):
    """Sections 2 et 3 : contrat de fourniture et bail commercial."""
    c = P.c
    P.pill('COURS 1 · 3e PARTIE · Chap. I · Sections 2 et 3')
    P.section(2, 'Le contrat de fourniture', TEAL)
    P.card('Définition', "Il organise la " + red('livraison de biens') + ", " + mark('ponctuellement') + " ou " + mark('de manière répétée') + ", selon les conditions convenues.", GREEN)

    # schéma : fournisseur -> restaurant chaque semaine
    top = P.y
    _box(P, 28, top, 120, 48, 'FOURNISSEUR', ORANGE, 12)
    _box(P, 272, top, 120, 48, 'RESTAURANT', BLUE, 12)
    for i, s in enumerate(['sem. 1', 'sem. 2', 'sem. 3']):
        y = top - 10 - i * 14
        P.arrow(154, y, 266, y, GREEN, 1.3, 6)
        P.label(s, 210, y + 2, GREEN, 8)
    P.label('produits alimentaires, chaque semaine', 210, top - 62, INK, 9.5)
    P.y = top - 80
    P.para("Clauses importantes :", size=10.5, gap=4)
    P.pills(['quantité', 'qualité', 'prix', 'délais', 'commandes', 'conditions de réception', 'livraison non conforme'], GREEN)

    P.section(3, 'Le bail commercial', TEAL)
    P.card('Définition', "Il permet à une personne d'" + red('utiliser un local') + " pour exercer une activité, dans les conditions définies par " + red('le contrat et la loi') + ".", PURPLE)

    # petite boutique dessinée
    top = P.y
    x0 = 36
    P.rrect(x0, top - 92, 108, 70, ORANGE, lw=2, r=4, ft=0.1)
    p = c.beginPath(); p.moveTo(x0 - 6, top - 22); p.lineTo(x0 + 54, top + 2); p.lineTo(x0 + 114, top - 22); p.close()
    c.setFillColor(tint(RED, 0.3)); c.setStrokeColor(RED); c.setLineWidth(2); c.drawPath(p, stroke=1, fill=1)
    P.rrect(x0 + 40, top - 92, 28, 42, BLUE, lw=1.6, r=3, ft=0.15)
    P.rrect(x0 + 10, top - 62, 22, 20, BLUE, lw=1.4, r=2, ft=0.1)
    P.rrect(x0 + 76, top - 62, 22, 20, BLUE, lw=1.4, r=2, ft=0.1)
    P.label('VÊTEMENTS', x0 + 54, top - 36, RED, 9, 'Kalam')
    P.label('le commerçant loue', x0 + 54, top - 106, INK, 9)
    P.label('un magasin', x0 + 54, top - 117, INK, 9)
    # liste du bail à droite
    P.y = top
    P.para(col('Le bail doit préciser :', PURPLE), x=168, w=224, size=10.5, gap=2)
    for it in ["l'identité du " + red('bailleur') + " et du " + red('locataire'), 'la désignation du local', 'le montant du ' + red('loyer'),
               'la ' + red('durée') + ' et le renouvellement', 'la répartition des charges', "les conditions d'utilisation du local"]:
        c.setFillColor(PURPLE); c.circle(174, P.y - 7, 2.4, stroke=0, fill=1)
        P.para(it, x=184, w=208, size=10, gap=1)
    P.y = min(P.y, top - 124) - 6
    P.postit('NB · Madagascar', "Les règles des baux commerciaux doivent être vérifiées selon la législation spéciale en vigueur et la situation du local. Les règles générales des obligations ne suffisent pas.", angle=1)


def p23(P):
    """Chap. II, sections 1 et 2 : prestation de services et mandat."""
    c = P.c
    P.pill("COURS 1 · 3e PARTIE · Chap. II · Prestation et organisation des affaires")
    P.section(1, 'La prestation de services', TEAL)
    P.card('1 · Définition', "Accord par lequel un " + red('prestataire') + " s'engage à " + red('fournir un service') + " à un " + blue('client') + ", généralement " + mark('contre rémunération') + ".", BLUE)
    # 4 exemples en grille
    ex = [('Consultant', 'réalise une étude', ORANGE), ('Informaticien', 'crée un site internet', BLUE),
          ('Maintenance', "d'équipements", GREEN), ('Cabinet', 'mission comptable', PURPLE)]
    top, bw = P.y, 85
    for i, (t, n, k) in enumerate(ex):
        _box(P, 28 + i * (bw + 8), top, bw, 50, t, k, 12, n)
    P.y = top - 64
    P.duo(('Le prestataire', "Exécute la " + red('mission prévue') + " conformément à ses engagements.", RED),
          ('Le client', "Paie la " + blue('rémunération convenue') + " selon les modalités applicables.", BLUE))
    P.para("À préciser dans le contrat :", size=10.5, gap=4)
    P.pills(['nature de la mission', 'délais', 'livrables attendus', 'conditions de paiement', 'limites de responsabilité'], ORANGE)

    P.section(2, 'Le contrat de mandat', TEAL)
    P.card('Définition', "Une personne (" + red('le mandant') + ") donne à une autre (" + blue('le mandataire') + ") le " + mark('pouvoir d\'accomplir un acte juridique') + " en son nom et pour son compte, " + red('dans les limites du pouvoir accordé') + ".", PURPLE)
    # triangle mandant / mandataire / tiers
    top = P.y
    _box(P, 28, top, 110, 40, 'MANDANT', RED, 12, "l'entreprise")
    _box(P, 282, top, 110, 40, 'MANDATAIRE', BLUE, 12, 'son représentant')
    _box(P, 155, top - 74, 110, 40, 'TIERS', GREEN, 12, 'le cocontractant')
    P.arrow(142, top - 20, 278, top - 20, PURPLE, 1.8, 8); P.label('donne pouvoir', 210, top - 14, PURPLE, 9)
    P.arrow(320, top - 44, 262, top - 82, BLUE, 1.6, 7); P.label('négocie, signe', 330, top - 72, BLUE, 9)
    P.arrow(158, top - 92, 90, top - 44, GREEN, 1.6, 7); P.label('engage le mandant', 82, top - 82, GREEN, 9)
    P.y = top - 128
    P.postit('Ne pas confondre', "Le prestataire n'a pas automatiquement le pouvoir de représenter son client. Les pouvoirs du mandataire doivent être déterminés avec précision.")


def p24(P):
    """Sections 3 et 4 : transport et sous-traitance."""
    c = P.c
    P.pill('COURS 1 · 3e PARTIE · Chap. II · Sections 3 et 4')
    P.section(3, 'Le contrat de transport', TEAL)
    P.card('Définition', "Il organise le " + red('déplacement') + " de " + mark('personnes') + " ou de " + mark('marchandises') + " dans les conditions prévues par les règles applicables.", ORANGE)

    # route Toliara -> Antananarivo avec camion
    top = P.y - 6
    c.setStrokeColor(GREY); c.setLineWidth(1); c.setDash(5, 4)
    p = c.beginPath(); p.moveTo(60, top - 60); p.curveTo(140, top - 10, 260, top - 90, 360, top - 30)
    c.drawPath(p, stroke=1, fill=0); c.setDash()
    for (x, y, t, k) in [(60, top - 60, 'Toliara', ORANGE), (360, top - 30, 'Antananarivo', BLUE)]:
        c.setFillColor(k); c.circle(x, y, 5, stroke=0, fill=1)
        P.label(t, x, y - 16, k, 11, 'Brush')
    # camion
    tx, ty = 180, top - 50
    P.rrect(tx, ty, 50, 26, TEAL, lw=1.6, r=3, ft=0.25)
    P.rrect(tx + 50, ty, 20, 18, TEAL, lw=1.6, r=3, ft=0.1)
    c.setFillColor(INK)
    for wx in (tx + 10, tx + 40, tx + 62): c.circle(wx, ty - 1, 4.5, stroke=0, fill=1)
    P.label('transporteur', tx + 35, ty - 16, TEAL, 9)
    P.y = top - 96
    P.para("Le contrat ou les " + red('documents de transport') + " peuvent préciser :", size=10.5, gap=4)
    P.pills(['nature des marchandises', 'départ et destination', 'délai', 'prix', 'responsabilités', 'documents nécessaires'], ORANGE)
    # 3 modes
    top = P.y
    for i, (t, k) in enumerate([('routier', ORANGE), ('maritime', BLUE), ('aérien', PURPLE)]):
        _box(P, 28 + i * 124, top, 116, 34, t, k, 13)
    P.y = top - 46
    P.para("Les " + red('règles spéciales') + " du transport s'examinent selon le mode utilisé.", size=10, gap=10)

    P.section(4, 'La sous-traitance', TEAL)
    P.card('Définition', "Une entreprise confie à une autre l'" + red('exécution d\'une partie') + " des travaux ou prestations qu'elle doit réaliser.", GREEN)
    top = P.y
    _box(P, 28, top, 100, 44, "MAÎTRE D'OUVRAGE", PURPLE, 10.5, 'le client')
    _box(P, 160, top, 100, 44, 'ENTREPRISE', BLUE, 12, 'construit le bâtiment')
    _box(P, 292, top, 100, 44, 'SOUS-TRAITANT', GREEN, 11, 'installation électrique')
    P.arrow(130, top - 22, 156, top - 22, PURPLE, 1.6, 7)
    P.arrow(262, top - 22, 288, top - 22, BLUE, 1.6, 7)
    P.y = top - 58
    P.para("Le contrat précise : " + mark('travaux confiés') + ", délais, prix, exigences de qualité, conditions de réception. Vérifier les règles particulières du secteur.", size=10, gap=6)


def p25(P):
    """Section 5 : le contrat de société + tableau de comparaison."""
    c = P.c
    P.pill('COURS 1 · 3e PARTIE · Chap. II · Section 5')
    P.section(5, 'Le contrat de société', TEAL)
    P.card('Définition', "Il organise la " + red('participation de plusieurs personnes') + " à un " + red('projet commun') + ", selon les conditions prévues par la loi.", PURPLE)
    P.letter("Loi n° 2003-036 du 30 janvier 2004 relative aux sociétés commerciales (sous réserve des modifications et textes applicables à vérifier).", title='Texte de référence à Madagascar', tcolor=RED, angle=-0.5)

    # schéma radial : statuts au centre
    cx, cy = 210, P.y - 92
    items = [('organisation', BLUE), ('apports', GREEN), ('fonctionnement', ORANGE), ('pouvoirs des dirigeants', RED),
             ('droits des associés', PURPLE), ('prise de décision', TEAL)]
    import math as _m
    for i, (t, k) in enumerate(items):
        a = _m.pi / 2 - i * _m.pi / 3
        x, y = cx + 128 * _m.cos(a), cy + 70 * _m.sin(a)
        P.arrow(cx + 46 * _m.cos(a), cy + 26 * _m.sin(a), x - 30 * _m.cos(a), y - 12 * _m.sin(a), k, 1.4, 6)
        tw = c.stringWidth(t, 'Kalam', 9) + 14
        P.rrect(x - tw / 2, y - 9, tw, 18, k, lw=1.5, r=9)
        c.setFillColor(k); c.setFont('Kalam', 9); c.drawCentredString(x, y - 4, t)
    P.rrect(cx - 50, cy - 22, 100, 44, PURPLE, lw=2.4, r=22, ft=0.2)
    c.setFillColor(PURPLE); c.setFont('Brush', 14); c.drawCentredString(cx, cy + 1, 'CONTRAT /')
    c.drawCentredString(cx, cy - 13, 'STATUTS')
    P.y = cy - 98

    P.subtitle('Ne pas confondre : 3 contrats différents', RED, 15)
    # tableau de comparaison
    rows = [('', 'Société', 'Travail', 'Prestation'),
            ('Objet', 'projet commun', 'travail sous', 'fournir un'),
            ('', 'entre associés', 'subordination', 'service'),
            ('Lien', 'associés', 'employeur /', 'prestataire /'),
            ('', 'égaux', 'salarié', 'client indépendant'),
            ('Contrepartie', 'part des', 'salaire', 'rémunération'),
            ('', 'bénéfices', '', 'convenue')]
    cols = [28, 112, 206, 300, 392]
    colors = [INK, PURPLE, ORANGE, BLUE]
    top, rh = P.y, 16
    P.rrect(28, top - rh * len(rows) - 6, 364, rh * len(rows) + 6, GREY, lw=1.4, r=8, ft=0.06)
    for j in range(1, 4):
        c.setStrokeColor(GREY); c.setLineWidth(0.6); c.line(cols[j], top - 4, cols[j], top - rh * len(rows) - 2)
    for i, r in enumerate(rows):
        y = top - 15 - i * rh
        if i in (1, 3, 5):
            c.setStrokeColor(GREY); c.setLineWidth(0.5); c.line(30, y + 12, 390, y + 12)
        for j, t in enumerate(r):
            if i == 0:
                c.setFont('Brush', 13); c.setFillColor(colors[j])
            elif j == 0:
                c.setFont('KalamB', 9); c.setFillColor(INK)
            else:
                c.setFont('Kalam', 9); c.setFillColor(INK)
            c.drawCentredString((cols[j] + cols[j + 1]) / 2, y, t)
    P.y = top - rh * len(rows) - 22
    P.para("Ces trois contrats n'ont " + red('ni le même objet, ni le même régime juridique') + ".", size=10, gap=4)


def p26(P):
    """Fiche « À retenir » de la 3e partie (style p.10 de l'original)."""
    c = P.c
    P.pill('COURS 1 · 3e PARTIE · Fiche de révision')
    P.section('!', 'À retenir', RED)
    cards = [
        ('Vente', "Le vendeur " + red('transfère un bien') + ", l'acheteur " + red('paie le prix') + ". Préciser quantité, qualité, prix, lieu, date.", BLUE),
        ('Fourniture', "Livraisons " + red('ponctuelles ou répétées') + " : quantité, qualité, délais, réception, non-conformité.", GREEN),
        ('Bail commercial', "Utiliser un " + red('local') + " pour une activité. À Madagascar : vérifier la " + red('législation spéciale') + ".", PURPLE),
        ('Prestation de services', "Fournir un " + red('service') + " contre rémunération : mission, délais, livrables, paiement.", ORANGE),
        ('Mandat', "Agir " + red('au nom et pour le compte') + " d'autrui, dans les limites du pouvoir. Le prestataire n'est pas un mandataire.", RED),
        ('Transport', "Déplacer personnes ou marchandises. Règles spéciales selon le mode : " + red('routier, maritime, aérien') + ".", TEAL),
        ('Sous-traitance', "Confier une " + red('partie') + " des travaux à une autre entreprise.", GREEN),
        ('Société', "Projet commun encadré par la " + red('loi n° 2003-036') + ". À distinguer du travail et de la prestation.", PURPLE),
    ]
    w = 177
    for i in range(0, len(cards), 2):
        top = P.y
        hs = [P._measure((a, b, k), w) for (a, b, k) in cards[i:i + 2]]
        h = max(hs)
        for j, (a, b, k) in enumerate(cards[i:i + 2]):
            P.card(a, b, k, x=28 + j * (w + 10), w=w, top=top, advance=False, minh=h, bsize=10)
        P.y = top - h - 10
    P.skip(6)
    P.postit('Méthode', "Face à un cas : 1) qualifier le contrat ; 2) lire les clauses ; 3) vérifier les règles spéciales applicables ; 4) en déduire les droits et obligations de chacun.", angle=-1)


PAGES = [p21, p22, p23, p24, p25, p26]
