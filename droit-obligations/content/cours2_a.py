"""Cours 2 (droit commercial malgache) : pages 44 à 51 (introduction ; 1re partie : histoire et sources)."""
from engine.draw import *
from content.cours1_d import _box
from content.cours1_e import _vflow


def title_page(P, n, title, sub, color, tags):
    """Page de garde d'un nouveau cours (en haut de page)."""
    c = P.c
    P.pill(f'NOUVEAU COURS · COURS {n}')
    top = P.y
    P.rrect(28, top - 120, 364, 120, color, lw=2.6, r=16, ft=0.12)
    c.setFillColor(color); c.setFont('Brush', 34); c.drawCentredString(210, top - 52, title)
    c.setFont('Kalam', 9.5); c.setFillColor(INK); c.drawCentredString(210, top - 78, sub)
    c.setStrokeColor(color); c.setLineWidth(1.4)
    p = c.beginPath(); xx, yy = 110, top - 90; p.moveTo(xx, yy)
    while xx < 310:
        p.curveTo(xx + 4, yy + 1.6, xx + 10, yy - 1.6, xx + 14, yy); xx += 14
    c.drawPath(p, stroke=1, fill=0)
    P.y = top - 104
    P.y -= 30
    P.pills(tags, color, x=40)


def p44(P):
    c = P.c
    title_page(P, 2, 'Droit commercial malgache', 'Matière : droit commercial · Domaine : droit des affaires · Pays : Madagascar', BLUE,
               ['histoire et sources', 'actes de commerce', 'commerçant', 'fonds de commerce', 'concurrence', 'arbitrage'])
    P.section('0', 'Introduction générale', TEAL)
    P.para("Commerçants, entreprises, importateurs, exportateurs, petites entreprises : le commerce fait vivre l'économie. Mais il ne peut pas reposer " + red('uniquement sur la confiance ou les habitudes') + " : il lui faut des règles.", size=10.5, gap=8)
    # 4 questions du droit commercial
    qs = [('Qui peut exercer ?', BLUE), ('Quelles obligations ?', GREEN), ('Comment protéger', ORANGE), ('Comment régler', RED)]
    sub = ['une activité commerciale', 'respecter', 'clients et partenaires', 'les conflits']
    top = P.y
    for i, ((t, k), s) in enumerate(zip(qs, sub)):
        x = 28 + i * 93
        P.rrect(x, top - 50, 85, 50, k, lw=1.8, r=9)
        c.setFillColor(k); c.setFont('Kalam', 9); c.drawCentredString(x + 42, top - 22, t)
        c.setFont('Indie', 8.5); c.drawCentredString(x + 42, top - 36, s)
    P.y = top - 64
    P.card('1 · Définition', "Branche du " + red('droit privé') + " qui regroupe les règles applicables aux " + red('actes de commerce') + ", aux " + red('commerçants') + " et à certaines activités économiques.", BLUE)
    P.para("Il encadre notamment :", size=10.5, gap=4)
    P.pills(['la profession commerciale', 'les actes de commerce', 'les entreprises commerciales', 'le fonds de commerce',
             'les relations entre commerçants', 'la concurrence', 'les difficultés des entreprises', 'le règlement des différends'], PURPLE)
    P.postit('Exemple', "Une commerçante de Toliara achète des vêtements à Antananarivo pour les revendre dans sa boutique : statut, obligations professionnelles, contrats avec ses fournisseurs, règles de concurrence... tout relève du droit commercial.")


def p45(P):
    c = P.c
    P.pill('COURS 2 · Introduction · Objectifs')
    P.section(2, 'Pourquoi étudier cette matière ?', TEAL)
    P.para("Pour comprendre le fonctionnement juridique des activités commerciales à Madagascar, et permettre aux futurs " + red('juristes, commerçants, gestionnaires et entrepreneurs') + " d'" + mark('anticiper les difficultés') + " et de " + mark('protéger leurs intérêts') + ".", gap=10)
    # 4 profils
    top = P.y
    for i, (t, k) in enumerate([('juriste', BLUE), ('commerçant', ORANGE), ('gestionnaire', GREEN), ('entrepreneur', PURPLE)]):
        x = 70 + i * 93
        P.stick(x, top - 70, k, 0.85)
        P.label(t, x, top - 84, k, 10, 'Brush')
    P.y = top - 104
    P.section(3, 'Objectifs du cours', TEAL)
    P.para("À la fin du cours, l'étudiant doit être capable de :", size=10.5, gap=6)
    objs = [("expliquer l'" + red('évolution historique') + " du droit commercial malgache", BLUE),
            ("identifier les principales " + red('sources'), GREEN),
            ("distinguer un " + red('acte de commerce') + " d'un " + red('acte civil'), ORANGE),
            ("déterminer comment on acquiert la " + red('qualité de commerçant'), PURPLE),
            ("expliquer la notion de " + red('fonds de commerce'), TEAL),
            ("distinguer la " + red('concurrence loyale') + " des " + red('pratiques interdites'), RED),
            ("comprendre l'" + red('arbitrage commercial'), BLUE),
            ("analyser un " + red('cas pratique') + " avec les textes applicables", GREEN)]
    for i, (t, k) in enumerate(objs):
        top = P.y
        P.chip(i + 1, 42, top - 9, k, 10)
        P.para(t, x=62, w=330, size=10.5, gap=2)
        P.y = min(P.y, top - 22) - 6
    P.skip(4)
    P.postit('Plan du cours 2', "1) histoire et sources ; 2) actes de commerce et commerçant ; 3) fonds de commerce ; 4) concurrence ; 5) arbitrage ; puis cas pratiques et révision.", angle=1)


def p46(P):
    c = P.c
    P.pill('COURS 2 · 1re PARTIE · Chap. I · Histoire du droit commercial')
    P.section('I', 'Une évolution historique', TEAL)
    P.subtitle('1 · Avant la colonisation', PURPLE, 16)
    P.para("Les échanges reposaient sur les " + red('usages locaux') + ", les " + red('marchés') + ", les relations producteurs / commerçants et les " + red('pratiques de crédit') + ".", gap=6)
    P.pills(['produits agricoles', 'bétail', 'produits artisanaux', 'marchandises'], GREEN)
    P.card('Nuance', "Toutes les régions de Madagascar " + red('ne connaissaient pas les mêmes règles') + " ni les mêmes usages.", ORANGE, bsize=10)
    # producteur -> commerçant, paiement en 2 temps
    base = P.y - 80
    P.stick(60, base, GREEN); P.stick(360, base, BLUE)
    P.label('producteur', 60, base - 12, GREEN, 10, 'Brush'); P.label('commerçant', 360, base - 12, BLUE, 10, 'Brush')
    P.arrow(100, base + 52, 320, base + 52, GREEN, 1.8, 8); P.label('la récolte', 210, base + 58, GREEN, 10, 'Brush')
    P.arrow(320, base + 30, 100, base + 30, BLUE, 1.6, 7); P.label('une partie du prix tout de suite', 210, base + 36, BLUE, 9)
    c.setDash(4, 3); P.arrow(320, base + 10, 100, base + 10, BLUE, 1.4, 7); c.setDash()
    P.label('le solde après la revente', 210, base + 16, BLUE, 9)
    P.y = base - 28
    P.pills(['confiance ?', 'preuve ?', 'exécution des engagements ?'], RED)

    P.subtitle("2 · L'influence du droit français", PURPLE, 16)
    P.para("La période coloniale a profondément marqué le commerce : le " + red('Code de commerce') + " français a influencé les textes appliqués. D'où des notions qui se ressemblent.", gap=6)
    P.letter("L'exposé des motifs reconnaît le caractère " + mark('ancien et insuffisamment adapté') + " du Code de commerce utilisé à Madagascar.", title='Loi n° 99-018 du 2 août 1999 (statut du commerçant)', tcolor=RED, angle=-0.5)
    P.card('Mais...', "Cette influence ne signifie pas que le droit malgache se confond avec le droit français : les " + red('lois adoptées par Madagascar') + " fondent l'ordre juridique national.", GREEN, bsize=10)


def p47(P):
    c = P.c
    P.pill('COURS 2 · 1re PARTIE · Chap. I · Sections 3 et 4')
    P.section('I', "Depuis l'indépendance", TEAL)
    P.para("Madagascar a progressivement développé " + red('son propre cadre législatif') + " :", gap=8)
    events = [('1999', 'Loi n° 99-018 du 2 août 1999', 'statut du commerçant', BLUE),
              ('2004', 'Loi n° 2003-036 du 30 janvier 2004', 'sociétés commerciales', GREEN),
              ('2004', 'Loi n° 2003-038 du 3 septembre 2004', 'fonds de commerce', ORANGE),
              ('2004', 'Loi n° 2003-042 du 3 septembre 2004', "procédures collectives d'apurement du passif", PURPLE),
              ('2014', 'Loi n° 2014-015', 'modifie la loi sur le fonds de commerce', TEAL),
              ('2018', 'Loi n° 2018-020 du 23 août 2018', 'refonte de la loi sur la concurrence', RED)]
    x0 = 70
    top = P.y
    c.setStrokeColor(INK); c.setLineWidth(2); c.line(x0, top - 6, x0, top - 6 - 58 * len(events) + 20)
    for i, (yr, law, dom, k) in enumerate(events):
        y = top - 18 - i * 58
        P.rrect(28, y - 12, 50, 24, k, lw=1.8, r=12, ft=0.25)
        c.setFillColor(k); c.setFont('Brush', 14); c.drawCentredString(53, y - 5, yr)
        P.rrect(96, y - 22, 296, 44, k, lw=1.6, r=9)
        c.setFillColor(k); c.setFont('KalamB', 10); c.drawString(106, y + 4, law)
        c.setFillColor(INK); c.setFont('Kalam', 10); c.drawString(106, y - 12, dom)
    P.y = top - 58 * len(events) - 6
    P.para(col('2003-2004 : ', GREEN) + "adoption groupée de plusieurs grandes lois (sociétés, fonds de commerce, procédures collectives).", size=9.5, gap=10)
    P.subtitle("4 · Le droit commercial aujourd'hui", PURPLE, 16)
    P.para("Règles nationales + droit civil + textes réglementaires + conventions internationales. Ses " + red('enjeux') + " :", size=10.5, gap=4)
    P.pills(['créer et développer les entreprises', 'sécuriser les transactions', 'transparence', 'lutter contre la déloyauté',
             'régler les conflits', 'échanges internationaux'], ORANGE)


def p48(P):
    c = P.c
    P.pill('COURS 2 · SCHÉMA N° 1 · à reproduire au tableau')
    P.section(1, 'Évolution historique', TEAL)
    _vflow(P, [('PRATIQUES COMMERCIALES TRADITIONNELLES', GREEN), ('INFLUENCE HISTORIQUE DU DROIT FRANÇAIS', BLUE),
               ("ÉVOLUTION DU DROIT APRÈS L'INDÉPENDANCE", ORANGE), ('LOIS MALGACHES SPÉCIFIQUES', PURPLE),
               ('DROIT COMMERCIAL MALGACHE CONTEMPORAIN', RED), ('ADAPTATION AUX NOUVEAUX ÉCHANGES ÉCONOMIQUES', TEAL)],
          x=52, bw=316, bh=46, gap=26, size=14)
    P.skip(24)
    P.card('Question', "Pourquoi un pays doit-il " + red('faire évoluer') + " son droit commercial ?", ORANGE, bsize=11)
    P.card('Réponse', "Parce que les activités économiques changent : " + mark("nouvelles formes d'entreprise") + ", " + mark('échanges internationaux') + ", " + mark('commerce électronique') + ", " + mark('pratiques de marché') + " peuvent nécessiter des règles adaptées.", GREEN, bsize=10.5)


def p49(P):
    c = P.c
    P.pill('COURS 2 · 1re PARTIE · Chap. II · Les sources écrites')
    P.section('II', 'Les sources écrites', TEAL)
    P.para("Textes juridiques qui organisent les activités commerciales.", size=10.5, gap=8)
    # mini pyramide
    top = P.y
    levels = [('Constitution', RED, 120), ('Code de commerce et lois spéciales', BLUE, 250), ('Règlements : décrets, arrêtés', GREEN, 364)]
    for i, (t, k, w) in enumerate(levels):
        y = top - i * 36
        x = 210 - w / 2
        P.rrect(x, y - 30, w, 30, k, lw=2, r=6, ft=0.18)
        c.setFillColor(k); c.setFont('Brush', 13); c.drawCentredString(210, y - 20, t)
    P.y = top - 3 * 36 - 10
    P.card('1 · La Constitution', "Norme " + red('fondamentale') + " : lois et règlements doivent la respecter. Elle fixe le cadre où s'exercent les compétences législatives et réglementaires.", RED, bsize=10)
    P.card('2 · Le Code de commerce', "Référence pour les règles commerciales générales (commerçants, actes de commerce, modifiés par la " + mark('loi n° 99-018') + "), en tenant compte des textes postérieurs qui ont " + red('modifié, complété ou abrogé') + " certaines dispositions.", BLUE, bsize=10)
    P.subtitle('3 · Les lois spéciales', PURPLE, 15)
    rows = [('Loi n° 99-018 du 2 août 1999', 'Statut du commerçant', BLUE), ('Loi n° 2003-036 du 30 janv. 2004', 'Sociétés commerciales', GREEN),
            ('Loi n° 2003-038 du 3 sept. 2004', 'Fonds de commerce', ORANGE), ('Loi n° 2003-042 du 3 sept. 2004', 'Procédures collectives', PURPLE),
            ('Loi n° 2003-041 du 3 sept. 2004', 'Sûretés', TEAL), ('Loi n° 2018-020 du 23 août 2018', 'Concurrence', RED)]
    top = P.y
    for i, (l, d, k) in enumerate(rows):
        y = top - i * 24
        c.setFillColor(INK); c.setFont('Kalam', 9.5); c.drawString(34, y - 14, l)
        P.arrow(222, y - 10, 244, y - 10, k, 1.3, 6)
        P.rrect(250, y - 19, 142, 18, k, lw=1.5, r=9)
        c.setFillColor(k); c.setFont('Kalam', 9); c.drawCentredString(321, y - 14, d)
    P.y = top - len(rows) * 24 - 8
    P.card('4 · Les règlements', "Décrets, arrêtés... précisent les " + red("modalités d'application") + ". Ex. : la loi prévoit une immatriculation, le règlement précise les formalités.", GREEN, bsize=10)


def p50(P):
    c = P.c
    P.pill('COURS 2 · 1re PARTIE · Chap. II · Sources internationales et usages')
    P.section('II', 'International et usages', TEAL)
    P.subtitle('Sources internationales', PURPLE, 16)
    P.para("Le commerce ne s'arrête pas aux frontières : acheter, vendre, transporter ou financer à l'étranger.", size=10.5, gap=6)
    # globe
    top = P.y
    cx, cy = 80, top - 50
    c.setStrokeColor(BLUE); c.setFillColor(tint(BLUE, 0.1)); c.setLineWidth(2); c.circle(cx, cy, 42, stroke=1, fill=1)
    c.setLineWidth(1); c.ellipse(cx - 18, cy - 42, cx + 18, cy + 42); c.line(cx - 42, cy, cx + 42, cy)
    c.line(cx - 37, cy + 20, cx + 37, cy + 20); c.line(cx - 37, cy - 20, cx + 37, cy - 20)
    P.y = top
    for t in ['traités et conventions en vigueur pour Madagascar', 'règles internationales de transport', "conventions relatives à l'arbitrage", 'règles uniformes professionnelles (si applicables au contrat)']:
        c.setFillColor(BLUE); c.circle(144, P.y - 7, 2.4, stroke=0, fill=1)
        P.para(t, x=154, w=238, size=10, gap=2)
    P.y = min(P.y, top - 100) - 6
    P.para("Vérifier pour chaque instrument son " + red("champ d'application") + " et son " + red('statut à Madagascar') + ".", size=10, gap=8)
    P.card('Attention · OHADA', "Madagascar " + red("n'est pas membre") + " de l'OHADA (Organisation pour l'harmonisation en Afrique du droit des affaires). Les Actes uniformes ne sont donc " + red('pas directement applicables') + " ; ils peuvent être étudiés en " + mark('droit comparé') + ".", RED, bsize=10)

    P.subtitle('Les usages commerciaux', PURPLE, 16)
    P.para("Pratiques " + red('régulièrement suivies') + " dans un secteur professionnel. Ils aident à interpréter ou exécuter les relations commerciales, dans les limites du droit applicable.", size=10.5, gap=6)
    P.duo(('Exemple', "Dans un secteur, les professionnels " + green('confirment les commandes par écrit') + " avant la livraison.", GREEN),
          ('Limite', "Un usage ne peut pas écarter automatiquement une " + red('règle légale impérative') + ".", RED))


def p51(P):
    c = P.c
    P.pill('COURS 2 · 1re PARTIE · Chap. II · Jurisprudence, doctrine, schéma n° 2')
    P.section('II', 'Jurisprudence et doctrine', TEAL)
    P.duo(('La jurisprudence', "Décisions des " + red('juridictions') + " : elles interprètent les textes et précisent leur application. Ex. : critères pour distinguer activité commerciale et activité civile.", PURPLE),
          ('La doctrine', "Analyses des " + red('universitaires et juristes') + " : comprendre, comparer, discuter. Pas la même force obligatoire qu'une loi.", TEAL))
    P.subtitle('Schéma n° 2 : les sources du droit commercial', PURPLE, 15)
    top = P.y
    _box(P, 85, top, 250, 34, 'DROIT COMMERCIAL MALGACHE', RED, 14)
    cols = [('SOURCES ÉCRITES', 'lois, codes, règlements', BLUE), ('INTERNATIONALES', 'traités, conventions', GREEN), ('PROFESSIONNELLES', 'usages', ORANGE)]
    for i, (t, n, k) in enumerate(cols):
        x = 28 + i * 124
        P.arrow(210, top - 36, x + 58, top - 62, k, 1.6, 7)
        _box(P, x, top - 64, 116, 50, t, k, 11.5, n)
    for i in range(3):
        x = 28 + i * 124
        P.arrow(x + 58, top - 116, 210, top - 146, INK, 1.2, 6)
    _box(P, 130, top - 148, 160, 34, 'INTERPRÉTATION', PURPLE, 14)
    P.arrow(170, top - 184, 110, top - 210, PURPLE, 1.6, 7); P.arrow(250, top - 184, 310, top - 210, PURPLE, 1.6, 7)
    _box(P, 40, top - 212, 140, 34, 'JURISPRUDENCE', PURPLE, 13)
    _box(P, 240, top - 212, 140, 34, 'DOCTRINE', TEAL, 13)
    P.y = top - 264
    P.postit('À retenir', "Les textes (écrits et internationaux) posent les règles ; les usages complètent ; la jurisprudence et la doctrine aident à interpréter. La doctrine n'a pas, en elle-même, la force obligatoire d'une loi.", angle=-1)


PAGES = [p44, p45, p46, p47, p48, p49, p50, p51]
