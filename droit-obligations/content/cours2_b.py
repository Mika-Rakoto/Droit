"""Cours 2 : pages 52 à 58 (2e partie : les actes de commerce et la qualité de commerçant)."""
from engine.draw import *
from content.cours1_d import _box
from content.cours1_e import _vflow


def _verdict(P, text, ok, k_ok=GREEN, k_no=BLUE, lab_ok='COMMERCIAL', lab_no='CIVIL'):
    """Ligne exemple + étiquette de verdict à droite."""
    c = P.c
    top = P.y
    P.para(text, x=34, w=262, size=10, gap=2)
    k = k_ok if ok else k_no
    lab = lab_ok if ok else lab_no
    P.rrect(306, top - 24, 86, 22, k, lw=2, r=11, ft=0.18)
    c.setFillColor(k); c.setFont('Brush', 12); c.drawCentredString(349, top - 18, lab)
    P.y = min(P.y, top - 28) - 8


def p52(P):
    c = P.c
    P.pill('COURS 2 · 2e PARTIE · Actes de commerce et qualité de commerçant')
    P.section('I', "L'acte de commerce", TEAL)
    P.card('1 · Définition', "Acte auquel le droit reconnaît un " + red('caractère commercial') + ".", BLUE)
    P.para("Pourquoi c'est important ? La qualification détermine :", size=10.5, gap=6)
    top = P.y - 34
    P.arrow(130, top - 4, 80, top - 30, ORANGE, 1.6, 7); P.arrow(290, top - 4, 340, top - 30, PURPLE, 1.6, 7)
    _box(P, 210 - 60, top + 16, 120, 22, 'QUALIFICATION', RED, 12)
    _box(P, 28, top - 32, 150, 40, 'les règles applicables', ORANGE, 12, "à l'opération")
    _box(P, 242, top - 32, 150, 40, 'les obligations', PURPLE, 12, 'professionnelles')
    P.y = top - 86
    P.letter("La loi n° 99-018 du 2 août 1999 a précisé la définition des actes de commerce dans le Code de commerce. L'" + mark('article 1-2') + " énumère notamment :",
             title='Article 1-2 du Code de commerce', tcolor=RED, angle=-0.4)
    P.pills(['achat en vue de la revente', 'opérations bancaires', 'opérations de change', 'courtage', 'assurance', 'transit',
             'certaines opérations entre commerçants', 'manufacture', 'transport', 'télécommunications'], RED)
    P.postit('Retenir la liste', "Pour apprendre l'article 1-2, regroupez : ACHETER pour revendre, ARGENT (banque, change, assurance), BOUGER (transit, transport, télécoms), FABRIQUER (manufacture), RELIER (courtage).")


def p53(P):
    c = P.c
    P.pill("COURS 2 · 2e PARTIE · Chap. I · Section 2")
    P.section(2, 'Les grandes catégories', TEAL)
    cats = [
        ('1 · Achat pour revendre', "Une commerçante achète " + red('100 sacs de riz') + " pour les revendre au marché. L'" + mark('intention de revendre') + " est essentielle : acheter du riz pour sa famille n'est pas un acte de commerce.", ORANGE),
        ('2 · Banque et finance', "Opérations bancaires, de change, certaines opérations financières : commerciales par les textes. Ex. : une " + red('banque accorde un crédit') + ". Réglementations particulières à respecter.", BLUE),
        ('3 · Transport', "Transport de marchandises dans le cadre d'une " + red('activité professionnelle') + ". Ex. : entre Toliara et Antananarivo, contre rémunération.", TEAL),
        ('4 · Manufacture', "Transformer des matières premières. Ex. : acheter du " + red('coton') + ", le transformer en " + red('vêtements') + ", les vendre.", PURPLE),
        ("5 · Intermédiaires", "Courtage, commission, agence. Ex. : mettre en relation un " + red('grossiste') + " et un " + red('détaillant') + ".", GREEN),
    ]
    for t, b, k in cats:
        P.card(t, b, k, bsize=10)
    # mini-schéma manufacture
    top = P.y
    for i, (t, k) in enumerate([('coton', GREEN), ('usine', PURPLE), ('vêtements', ORANGE), ('vente', RED)]):
        _box(P, 28 + i * 94, top, 80, 32, t, k, 13)
        if i < 3: P.arrow(28 + i * 94 + 82, top - 16, 28 + (i + 1) * 94 - 2, top - 16, INK, 1.4, 6)
    P.y = top - 44
    P.label('la chaîne de la manufacture', 210, P.y, GREY, 9)


def p54(P):
    c = P.c
    P.pill('COURS 2 · 2e PARTIE · Chap. I · Sections 3 et 4')
    P.section(3, 'Acte civil ou commercial ?', TEAL)
    P.duo(('Acte civil', "Relève du " + blue('droit civil') + " lorsque les règles lui attribuent cette nature.", BLUE),
          ('Acte commercial', "Relève du " + green('droit commercial') + " s'il remplit les critères de la loi.", GREEN))
    _verdict(P, "1. Un particulier achète " + red('un téléphone') + " pour son usage personnel.", False)
    _verdict(P, "2. Un commerçant achète " + red('cinquante téléphones') + " pour les revendre dans son magasin.", True)
    _verdict(P, "3. Une personne vend " + red('occasionnellement') + " un meuble usagé lui appartenant.", False, lab_no='PAS AUTOMAT.')
    P.skip(4)
    P.section(4, 'Nature, forme, accessoire', TEAL)
    P.para("Classification à utiliser " + red('avec prudence') + " :", size=10.5, gap=8)
    P.card('A · Par nature', "Commercial en raison de son " + red('objet') + " ou de l'activité dans laquelle il s'inscrit. Ex. : achat de marchandises pour les revendre.", ORANGE, bsize=10)
    P.card('B · Par la forme', "Dans certains systèmes, commercial en raison de sa " + red('forme juridique') + ". À Madagascar, " + mark('vérifier le fondement légal') + " avant de qualifier ainsi un acte.", PURPLE, bsize=10)
    P.card('C · Par accessoire', "Acte normalement civil rattaché à une activité commerciale car accompli " + red('pour ses besoins') + ". Ex. : un commerçant achète du matériel pour équiper son magasin.", TEAL, bsize=10)


def p55(P):
    c = P.c
    P.pill('COURS 2 · SCHÉMA N° 3 · à reproduire au tableau')
    P.section(3, "La qualification d'un acte", TEAL)
    _vflow(P, [('OPÉRATION RÉALISÉE', TEAL), ('QUEL EST SON OBJET ?', PURPLE)], x=92, bw=236, bh=46, gap=30, size=15)
    top = P.y
    P.arrow(170, top - 2, 108, top - 36, ORANGE, 2, 8); P.arrow(250, top - 2, 312, top - 36, BLUE, 2, 8)
    _box(P, 28, top - 38, 160, 44, 'ACHAT POUR REVENTE', ORANGE, 13)
    _box(P, 232, top - 38, 160, 44, 'USAGE PERSONNEL', BLUE, 13)
    P.arrow(108, top - 84, 108, top - 112, ORANGE, 1.8, 7); P.arrow(312, top - 84, 312, top - 112, BLUE, 1.8, 7)
    _box(P, 28, top - 114, 160, 54, 'ACTE COMMERCIAL', GREEN, 14, 'si les conditions sont réunies')
    _box(P, 232, top - 114, 160, 54, 'ACTE CIVIL', BLUE, 14, 'en principe')
    # petites icônes
    for x, k in [(108, ORANGE), (312, BLUE)]:
        pass
    P.y = top - 190
    P.postit('Schéma simplifié', "D'autres actes peuvent être commerciaux même sans achat pour revendre : banque, transport, manufacture, courtage... (voir l'article 1-2).", angle=1)
    P.card('Exercice express', "Qualifiez : (a) une épicière achète 20 cartons de lait pour son magasin ; (b) un étudiant achète un ordinateur pour ses cours ; (c) une entreprise transporte du ciment contre rémunération.", ORANGE, bsize=10)
    P.card('Réponses', "(a) " + green('commercial') + " : achat pour revendre ; (b) " + blue('civil') + " en principe : usage personnel ; (c) " + green('commercial') + " : transport professionnel.", GREEN, bsize=10)


def p56(P):
    c = P.c
    P.pill('COURS 2 · 2e PARTIE · Chap. II · La qualité de commerçant')
    P.section('II', 'Qui est commerçant ?', TEAL)
    P.letter("Sont commerçants ceux qui accomplissent des " + mark('actes de commerce') + " à " + mark('titre indépendant') + ", dans un " + mark('but lucratif') + ", et en font leur " + mark('profession habituelle') + ".",
             title='Article 1-1 du Code de commerce (loi n° 99-018)', tcolor=RED, angle=-0.4)
    # 4 conditions = commerçant
    top = P.y
    conds = [('Actes de', 'commerce', ORANGE), ('Indépen-', 'dance', BLUE), ('But', 'lucratif', GREEN), ('Habitude', '', PURPLE)]
    for i, (a, b, k) in enumerate(conds):
        x = 28 + i * 78
        P.rrect(x, top - 44, 64, 44, k, lw=2, r=9)
        c.setFillColor(k); c.setFont('Brush', 12)
        c.drawCentredString(x + 32, top - 20 if b else top - 26, a)
        if b: c.drawCentredString(x + 32, top - 34, b)
        c.setFillColor(GREY); c.setFont('Brush', 18)
        c.drawCentredString(x + 71, top - 28, '+' if i < 3 else '=')
    P.rrect(342, top - 44, 50, 44, RED, lw=2.4, r=9, ft=0.22)
    P.stick(367, top - 42, RED, 0.62)
    P.y = top - 58
    P.label('les 4 conditions sont cumulatives', 210, P.y + 2, RED, 10, 'Brush')
    P.skip(10)
    rows = [
        (1, 'Accomplir des actes de commerce', "Ex. : acheter " + red('régulièrement') + " des marchandises pour les revendre.", ORANGE),
        (2, 'Agir à titre indépendant', "Pour son " + red('propre compte') + ". Le salarié qui vend les produits de son employeur n'est pas commerçant pour cela.", BLUE),
        (3, 'Rechercher un but lucratif', "Logique de " + red('bénéfices') + ", sans obligation d'en faire chaque mois : une entreprise peut subir des pertes.", GREEN),
        (4, "Exercer de manière habituelle", "Une " + red('opération isolée') + " ne suffit pas : vendre une fois son vieux réfrigérateur ne rend pas commerçant ; acheter régulièrement de l'électroménager pour le revendre, si.", PURPLE),
    ]
    for n, t, b, k in rows:
        top = P.y
        P.chip(n, 40, top - 10, k, 10)
        c.setFillColor(k); c.setFont('Brush', 14); c.drawString(58, top - 15, t)
        P.y = top - 22
        P.para(b, x=58, w=334, size=10, gap=8)


def p57(P):
    c = P.c
    P.pill('COURS 2 · 2e PARTIE · Chap. II · Sections 3 à 5')
    P.section('II', 'Obligations et limites', TEAL)
    P.subtitle('3 · Les obligations du commerçant', PURPLE, 16)
    obs = [('immatriculation', BLUE), ('comptabilité', GREEN), ('conservation des documents', ORANGE), ('obligations fiscales', RED),
           ('concurrence', PURPLE), ('réglementation du secteur', TEAL), ('protection des consommateurs', BLUE)]
    # radial autour du commerçant
    cx, cy = 210, P.y - 92
    import math as _m
    for i, (t, k) in enumerate(obs):
        a = _m.pi / 2 - i * 2 * _m.pi / len(obs)
        x, y = cx + 130 * _m.cos(a), cy + 74 * _m.sin(a)
        P.arrow(cx + 36 * _m.cos(a), cy + 30 * _m.sin(a), x - 34 * _m.cos(a), y - 12 * _m.sin(a), k, 1.3, 6)
        tw = c.stringWidth(t, 'Kalam', 9) + 14
        P.rrect(x - tw / 2, y - 9, tw, 18, k, lw=1.5, r=9)
        c.setFillColor(k); c.setFont('Kalam', 9); c.drawCentredString(x, y - 4, t)
    P.stick(cx, cy - 28, RED, 0.75)
    P.y = cy - 102
    P.para("Elles varient selon : " + red('personne physique ou société') + ", nature et taille de l'entreprise.", size=10, gap=10)
    P.subtitle('4 · Les limites à la liberté du commerce', PURPLE, 16)
    P.para("La liberté d'entreprendre " + red("n'est pas sans condition") + " :", size=10.5, gap=4)
    P.pills(['autorisations', 'qualifications professionnelles', 'contrôles particuliers', 'incapacités', 'incompatibilités', 'interdictions'], RED)
    P.duo(('Boutique ordinaire', "Ouvrir une boutique de vêtements : activité " + green('libre') + " (avec les formalités).", GREEN),
          ('Activité bancaire', "Soumise à une " + red('réglementation spéciale') + " : on ne l'ouvre pas comme une boutique.", RED))
    P.subtitle('5 · La preuve des actes de commerce', PURPLE, 16)
    P.letter("Les actes de commerce peuvent être prouvés " + mark('par tous moyens') + " à l'égard des commerçants.", title='Article 4-1 de la loi n° 99-018', tcolor=RED, angle=0.5)
    P.para("Mais toute preuve n'est pas " + red('automatiquement recevable ou suffisante') + " : textes spéciaux et circonstances du litige comptent.", size=10, gap=4)


def p58(P):
    c = P.c
    P.pill('COURS 2 · 2e PARTIE · Fiche de révision')
    P.section('!', 'À retenir', RED)
    rows = [('Acte de commerce', 'activité qualifiée de commerciale par la loi', 'achat pour revendre', ORANGE),
            ('Indépendance', 'activité exercée à titre indépendant', "exploitation d'une boutique", BLUE),
            ('But lucratif', "recherche d'un gain économique", 'revente avec marge', GREEN),
            ('Habitude', 'exercice professionnel régulier', 'commerce quotidien de vêtements', PURPLE),
            ('Formalités', "obligations liées à l'activité", 'immatriculation si requise', RED)]
    P.subtitle('Tableau récapitulatif', PURPLE, 15)
    for t, e, x, k in rows:
        top = P.y
        P.rrect(28, top - 46, 364, 46, k, lw=1.8, r=9)
        c.setFillColor(k); c.setFont('Brush', 14); c.drawString(38, top - 18, t)
        c.setFillColor(INK); c.setFont('Kalam', 9.5); c.drawString(38, top - 34, e)
        c.setFillColor(HexColor('#4a5070')); c.setFont('Indie', 9.5); c.drawRightString(384, top - 18, 'ex. : ' + x)
        P.y = top - 54
    P.skip(6)
    w = 177
    cards = [('Acte de commerce', "Art. 1-2 : achat pour revendre, banque, change, courtage, assurance, transit, manufacture, transport, télécoms.", BLUE),
             ('Civil ou commercial ?', "Regarder l'" + red('objet') + " : revente = commercial ; usage personnel = civil en principe.", GREEN),
             ('Commerçant', "Art. 1-1 : actes de commerce + indépendance + but lucratif + habitude.", RED),
             ('Preuve', "Art. 4-1 : " + red('par tous moyens') + " entre commerçants, sans automatisme.", PURPLE)]
    for i in range(0, 4, 2):
        top = P.y
        h = max(P._measure(cd, w) for cd in cards[i:i + 2])
        for j, (a, b, k) in enumerate(cards[i:i + 2]):
            P.card(a, b, k, x=28 + j * (w + 10), w=w, top=top, advance=False, minh=h, bsize=10)
        P.y = top - h - 10
    P.postit('Piège classique', "Le salarié vendeur n'est pas commerçant ; la vente isolée d'un bien personnel ne rend pas commerçant.", angle=-1)


PAGES = [p52, p53, p54, p55, p56, p57, p58]
