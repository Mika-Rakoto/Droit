"""Cours 3 (initiation au droit du travail malgache) : pages 75 à 81 (introduction ; fondements ; contrat ; salaire)."""
from engine.draw import *
from content.cours1_d import _box
from content.cours2_a import title_page


def balance(P, left, right, lk, rk, top, title=None, tk=PURPLE):
    """Balance équilibrée : left / right = listes de lignes."""
    c = P.c
    cx = 210
    c.setStrokeColor(INK); c.setLineWidth(2)
    c.line(cx, top - 150, cx, top - 18); c.line(cx - 36, top - 150, cx + 36, top - 150)
    c.line(cx - 120, top - 28, cx + 120, top - 28)
    c.setFillColor(INK); c.circle(cx, top - 22, 5, stroke=0, fill=1)
    for sx, lines, k in [(cx - 120, left, lk), (cx + 120, right, rk)]:
        c.setStrokeColor(k); c.setLineWidth(1.2)
        c.line(sx, top - 28, sx - 44, top - 58); c.line(sx, top - 28, sx + 44, top - 58)
        h = 18 + 13 * len(lines)
        P.rrect(sx - 62, top - 58 - h, 124, h, k, lw=2, r=9)
        c.setFillColor(k); c.setFont('Kalam', 9.5)
        for i, ln in enumerate(lines):
            c.drawCentredString(sx, top - 72 - i * 13, ln)
    if title:
        P.label(title, cx, top - 6, tk, 13, 'Brush')


def p75(P):
    c = P.c
    title_page(P, 3, 'Droit du travail malgache', 'Initiation · Notions fondamentales · Relations individuelles et collectives de travail', ORANGE,
               ['sources', 'contrat de travail', 'salaire et SME', 'durée et congés', 'discipline', 'rupture', 'représentants', 'santé et sécurité'])
    P.section('0', 'Introduction générale', TEAL)
    P.card('Définition', "Branche du " + red('droit privé') + " qui régit les relations entre " + red('employeurs') + " et " + red('travailleurs') + " : une personne met son activité au service d'une autre, moyennant une " + mark('rémunération') + ", dans un " + mark('lien de subordination juridique') + ".", BLUE, bsize=10.5)
    P.para("À Madagascar, deux objectifs complémentaires :", size=10.5, gap=6)
    top = P.y - 14
    balance(P, ['PROTÉGER', 'le travailleur', '(partie souvent', 'la plus vulnérable)'],
            ["PERMETTRE à l'employeur", 'de diriger, organiser,', 'contrôler, sanctionner', '(dans les limites de la loi)'], GREEN, RED, top, 'ÉQUILIBRE')
    P.y = top - 166
    P.postit('La difficulté fondamentale', "Trouver l'équilibre entre le pouvoir de direction de l'employeur et les droits fondamentaux du salarié : dignité, santé, sécurité, droit au repos.", angle=-1)


def p76(P):
    c = P.c
    P.pill('COURS 3 · Introduction · Problématique et objectifs')
    P.section('?', 'Problématique générale', TEAL)
    P.letter("Comment le droit du travail malgache permet-il de concilier le " + mark('lien de subordination') + " qui caractérise la relation salariale avec la " + mark('protection des droits, de la santé et de la dignité') + " du travailleur ?",
             title='La question qui guide tout le cours', tcolor=RED, angle=-0.5)
    P.section('!', 'Objectifs', TEAL)
    objs = [('identifier les ' + red('sources') + ' du droit du travail', BLUE), ('comprendre les éléments du ' + red('contrat de travail'), GREEN),
            ('connaître les règles du ' + red('salaire') + ', du SMIG / SME et de la ' + red('durée du travail'), ORANGE),
            ('distinguer ' + red('repos hebdomadaire') + ', ' + red('jours fériés') + ' et ' + red('congés'), PURPLE),
            ('comprendre le ' + red('pouvoir disciplinaire'), RED), ('identifier les modes de ' + red('rupture') + ' du contrat', TEAL),
            ('comprendre le rôle des ' + red('représentants du personnel'), BLUE), ('expliquer la protection de la ' + red('santé et de la sécurité'), GREEN)]
    for i, (t, k) in enumerate(objs):
        top = P.y
        P.chip(i + 1, 42, top - 9, k, 10)
        P.para(t, x=62, w=330, size=10.5, gap=2)
        P.y = min(P.y, top - 22) - 6
    P.skip(6)
    P.card('Attention · texte à jour', "Le Code du travail de référence est désormais la " + red('loi n° 2024-014 du 14 août 2024') + " (publiée au Journal officiel le 4 novembre 2024), qui a remplacé la loi n° 2003-044 du 28 juillet 2004.", RED, bsize=10)


def p77(P):
    c = P.c
    P.pill('COURS 3 · 1re PARTIE · Chap. I · Les sources du droit du travail')
    P.section('I', 'Les sources nationales', TEAL)
    top = P.y
    levels = [('Constitution', RED, 130), ('Code du travail', BLUE, 200), ('Décrets et arrêtés', GREEN, 270), ('Conventions collectives', PURPLE, 330), ('Contrat de travail', ORANGE, 364)]
    for i, (t, k, w) in enumerate(levels):
        y = top - i * 32
        P.rrect(210 - w / 2, y - 27, w, 27, k, lw=2, r=6, ft=0.18)
        c.setFillColor(k); c.setFont('Brush', 13); c.drawCentredString(210, y - 18, t)
    P.y = top - 5 * 32 - 10
    P.card('1 · La Constitution', "Fondement supérieur : libertés fondamentales, " + red('égalité devant la loi') + ", protection de la personne, à prendre en compte dans les relations de travail.", RED, bsize=10)
    P.card('2 · Le Code du travail', "Loi n° 2024-014 du 14 août 2024 (remplace la loi n° 2003-044 du 28 juillet 2004). Il fixe les règles sur :", BLUE, bsize=10)
    P.pills(['recrutement et contrat', 'rémunération', 'durée du travail', 'congés et repos', 'discipline', 'rupture', 'représentation', 'santé et sécurité'], BLUE)
    P.card('3 · Les textes réglementaires', "Décrets et arrêtés : modalités du " + red('salaire minimum') + ", conditions de travail, santé et sécurité.", GREEN, bsize=10)
    P.card('4 · Les conventions collectives', "Accords entre " + red('représentants des employeurs et des travailleurs') + " : conditions d'emploi d'une profession, d'une branche ou d'une entreprise.", PURPLE, bsize=10)
    P.card('5 · Le contrat de travail', "Source d'obligations, mais ses clauses doivent " + red('respecter la loi et les conventions') + ".", ORANGE, bsize=10)


def p78(P):
    c = P.c
    P.pill('COURS 3 · 1re PARTIE · Chap. I · Section 2')
    P.section(2, 'Les sources internationales', TEAL)
    P.para("Madagascar est lié par des instruments internationaux relatifs au travail :", gap=8)
    top = P.y
    cx, cy = 210, top - 80
    c.setStrokeColor(BLUE); c.setFillColor(tint(BLUE, 0.12)); c.setLineWidth(2.4); c.circle(cx, cy, 48, stroke=1, fill=1)
    c.setFillColor(BLUE); c.setFont('Brush', 26); c.drawCentredString(cx, cy - 4, 'OIT')
    c.setFont('Indie', 7.5); c.drawCentredString(cx, cy - 20, 'Organisation internationale')
    c.drawCentredString(cx, cy - 30, 'du Travail')
    items = [('conventions de l\'OIT', BLUE, -150, 50), ('droits humains', GREEN, 150, 50), ('liberté syndicale', PURPLE, -150, -10),
             ('travail des enfants', RED, 150, -10), ('égalité professionnelle', ORANGE, -150, -66), ('sécurité au travail', TEAL, 150, -66)]
    for t, k, dx, dy in items:
        x, y = cx + dx * 0.88, cy + dy
        tw = c.stringWidth(t, 'Kalam', 9.5) + 16
        P.rrect(x - tw / 2, y - 10, tw, 20, k, lw=1.6, r=10)
        c.setFillColor(k); c.setFont('Kalam', 9.5); c.drawCentredString(x, y - 4, t)
        P.arrow(cx + (50 if dx > 0 else -50), cy + dy * 0.5, x - (tw / 2 + 2 if dx > 0 else -(tw / 2 + 2)), y, k, 1.2, 5)
    P.y = cy - 96
    P.para("L'OIT joue un " + red('rôle essentiel') + " dans l'élaboration des normes internationales du travail. Ex. : conventions n° 155 (sécurité et santé des travailleurs) et n° 187 (cadre promotionnel pour la sécurité et la santé).", size=10, gap=12)
    P.postit('À retenir', "Le droit du travail malgache ne se limite pas au Code du travail : il articule normes constitutionnelles, législatives, réglementaires, conventionnelles et internationales.", angle=-1)
    P.subtitle('Exercice express', ORANGE, 15)
    P.para("Classez du plus fort au plus faible : contrat de travail, Constitution, décret sur le SME, Code du travail.", size=10.5, gap=4)
    P.para(col('Réponse : ', GREEN) + "Constitution, Code du travail, décret sur le SME, contrat de travail.", size=10, font='Indie', gap=4)


def p79(P):
    c = P.c
    P.pill('COURS 3 · 2e PARTIE · Chap. II · Le contrat de travail')
    P.section('II', 'Le contrat de travail', TEAL)
    P.card('Définition', "Convention par laquelle un " + red('salarié') + " s'engage à exercer une activité au profit d'un " + red('employeur') + ", " + mark('sous son autorité') + ", en contrepartie d'une " + mark('rémunération') + ".", BLUE)
    P.para("Trois éléments le caractérisent :", size=10.5, gap=6)
    c2 = P.c
    top = P.y
    for i, (t, s, k) in enumerate([('PRESTATION', 'de travail', ORANGE), ('RÉMUNÉRATION', 'le salaire', GREEN), ('SUBORDINATION', 'juridique', RED)]):
        x = 28 + i * 126
        P.rrect(x, top - 48, 112, 48, k, lw=2.2, r=10)
        c2.setFillColor(k); c2.setFont('Brush', 13); c2.drawCentredString(x + 56, top - 22, t)
        c2.setFont('Indie', 9); c2.drawCentredString(x + 56, top - 37, s)
        if i < 2:
            c2.setFillColor(GREY); c2.setFont('Brush', 20); c2.drawCentredString(x + 119, top - 30, '+')
    P.y = top - 60
    P.para("= " + red('CONTRAT DE TRAVAIL'), size=12, align=TA_CENTER, gap=10)
    P.card('1 · La prestation', "Enseigner, conduire, vendre, produire, administrer, construire...", ORANGE, bsize=10)
    P.card('2 · La rémunération', "Un salaire de base et différents accessoires.", GREEN, bsize=10)
    P.card('3 · Le lien de subordination', "L'employeur peut :", RED, bsize=10)
    P.pills(['donner des instructions', 'organiser le travail', 'contrôler les tâches', 'sanctionner les manquements'], RED)
    P.duo(('Salarié', "Travaille " + red("sous l'autorité") + " d'un employeur : subordination.", BLUE),
          ('Indépendant', "Travaille " + green('pour son compte') + ", sans subordination.", GREEN))
    P.postit('Exemple', "Un enseignant d'une école privée doit respecter un emploi du temps, suivre les instructions de la direction et reçoit un salaire mensuel : il peut être lié par un contrat de travail.")


def p80(P):
    c = P.c
    P.pill('COURS 3 · 2e PARTIE · Chap. II · Sections 2 et 3')
    P.section(2, 'Les catégories de contrats', TEAL)
    P.duo(('CDI', "Contrat à durée " + blue('indéterminée') + " : sans date de fin fixée. " + mark('Forme normale') + " quand l'emploi est permanent.", BLUE),
          ('CDD', "Contrat à durée " + orange('déterminée') + " : besoin temporaire prévu par la loi. Conditions de " + red('forme, durée, renouvellement') + ".", ORANGE))
    # frise CDI / CDD
    top = P.y
    c.setStrokeColor(BLUE); c.setLineWidth(3); c.line(40, top - 12, 380, top - 12)
    P.arrow(360, top - 12, 392, top - 12, BLUE, 3, 10)
    P.label('CDI : pas de terme', 120, top - 4, BLUE, 11, 'Brush')
    c.setStrokeColor(ORANGE); c.line(40, top - 42, 230, top - 42)
    c.setFillColor(ORANGE); c.circle(40, top - 42, 4, stroke=0, fill=1); c.circle(230, top - 42, 4, stroke=0, fill=1)
    P.label('CDD : un début et une fin', 135, top - 34, ORANGE, 11, 'Brush'); P.label('terme', 230, top - 58, ORANGE, 9)
    P.y = top - 76
    P.para("Autres formes selon la loi : " + mark('temps partiel') + ", " + mark('saisonnier') + ", " + mark('temporaire') + ", " + mark('apprentissage') + ".", size=10, gap=10)
    P.section(3, 'Les obligations des parties', TEAL)
    rows = [('payer le salaire', 'exécuter le travail convenu'), ('respecter les conditions légales', 'respecter les instructions licites'),
            ('assurer la sécurité au travail', 'respecter les règles de sécurité'), ('respecter la dignité du salarié', 'loyauté professionnelle'),
            ('accorder repos et congés légaux', 'respecter les horaires convenus')]
    top = P.y
    P.rrect(28, top - 30 - 26 * len(rows), 176, 30 + 26 * len(rows), RED, lw=2, r=10, ft=0.08)
    P.rrect(216, top - 30 - 26 * len(rows), 176, 30 + 26 * len(rows), BLUE, lw=2, r=10, ft=0.08)
    c.setFont('Brush', 14); c.setFillColor(RED); c.drawCentredString(116, top - 20, "L'employeur")
    c.setFillColor(BLUE); c.drawCentredString(304, top - 20, 'Le travailleur')
    for i, (a, b) in enumerate(rows):
        y = top - 46 - i * 26
        c.setFont('Kalam', 9.5); c.setFillColor(INK)
        c.drawCentredString(116, y, a); c.drawCentredString(304, y, b)
        P.arrow(196, y + 3, 224, y + 3, GREY, 1, 4); P.arrow(224, y + 3, 196, y + 3, GREY, 1, 4)
    P.y = top - 30 - 26 * len(rows) - 16
    P.card('Point essentiel', "L'employeur " + red("ne devient pas propriétaire") + " du temps, du corps ou de la personne du salarié. Son pouvoir est limité par la loi et les droits fondamentaux.", PURPLE, bsize=10)


def p81(P):
    c = P.c
    P.pill('COURS 3 · 2e PARTIE · Chap. III · Le salaire et le SME')
    P.section('III', 'Le salaire', TEAL)
    P.card('1 · La notion', "La " + red('contrepartie financière') + " du travail fourni.", GREEN, bsize=10.5)
    P.pills(['salaire de base', 'primes', 'indemnités salariales', 'avantages en nature', 'majorations légales'], GREEN)
    top = P.y
    _box(P, 28, top, 140, 50, 'SALAIRE BRUT', BLUE, 14, 'avant retenues')
    _box(P, 252, top, 140, 50, 'SALAIRE NET', GREEN, 14, 'effectivement versé')
    P.arrow(172, top - 25, 248, top - 25, RED, 2, 8); P.label('- retenues', 210, top - 18, RED, 10, 'Brush')
    P.y = top - 64
    P.subtitle('2 · Le salaire minimum', PURPLE, 16)
    P.para("On dit souvent " + red('SMIG') + " (salaire minimum interprofessionnel garanti). Le Code du travail parle de " + red("salaire minimum d'embauche (SME)") + " : seuil minimum selon la catégorie et le secteur.", size=10.5, gap=8)
    top = P.y
    P.rrect(68, top - 76, 284, 76, RED, lw=2.8, r=14, ft=0.14)
    c.setFillColor(RED); c.setFont('Brush', 30); c.drawCentredString(210, top - 36, '315 000 Ar / mois')
    c.setFillColor(INK); c.setFont('Kalam', 9.5); c.drawCentredString(210, top - 54, 'SME, régime général, secteur non agricole')
    c.setFont('Indie', 9); c.drawCentredString(210, top - 67, 'depuis le 1er octobre 2026 (décret n° 2026-1358, CNaPS)')
    P.y = top - 90
    P.para("Régime agricole : " + mark('à vérifier sur le barème 2026') + ". Ne pas confondre le minimum de la 1re catégorie avec ceux des catégories supérieures.", size=9.5, gap=10)
    P.subtitle('3 · La protection du salaire', PURPLE, 16)
    for i, (t, k) in enumerate([('respect du minimum légal', BLUE), ('égalité de rémunération, sans discrimination', GREEN), ('paiement régulier', ORANGE),
                                ('protection contre les retenues injustifiées', RED), ('justification des éléments de rémunération', PURPLE)]):
        top = P.y
        P.chip(i + 1, 42, top - 8, k, 9)
        P.para(t, x=60, w=332, size=10, gap=2)
        P.y = min(P.y, top - 20) - 2
    P.skip(6)
    P.eq3(['250 000 Ar', 'proposés'], ['315 000 Ar', 'SME'], ['NON CONFORME', '(- 65 000 Ar)'], ORANGE, BLUE, RED, op='<')


PAGES = [p75, p76, p77, p78, p79, p80, p81]
