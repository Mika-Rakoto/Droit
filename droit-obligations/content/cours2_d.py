"""Cours 2 : pages 64 à 74 (4e partie : la concurrence ; 5e partie : l'arbitrage commercial)."""
from engine.draw import *
from content.cours1_d import _box
from content.cours1_e import _vflow
from content.cours1_f import _questions, _corrige, _fondement
from content.cours2_c import _shop


def p64(P):
    c = P.c
    P.pill('COURS 2 · 4e PARTIE · La concurrence et les pratiques déloyales')
    P.section('I', 'La liberté de concurrence', TEAL)
    P.card('1 · Définition', "Situation où " + red('plusieurs entreprises') + " proposent des biens ou des services et cherchent à " + red('attirer les clients') + ".", BLUE)
    top = P.y - 6
    for i, (lab, k) in enumerate([('BOUTIQUE A', ORANGE), ('BOUTIQUE B', GREEN), ('BOUTIQUE C', PURPLE)]):
        _shop(P, 40 + i * 120, top, lab, w=100)
    P.y = top - 120
    P.label('trois boutiques de vêtements dans le même quartier de Toliara', 210, P.y, INK, 9.5)
    P.skip(12)
    P.pills(['meilleure qualité', 'prix compétitifs', 'innovation', 'meilleur service'], GREEN)
    P.para("Cette concurrence est " + green('normale') + " tant qu'elle respecte les règles applicables.", size=10, gap=10)
    P.subtitle('2 · Le fondement juridique', PURPLE, 16)
    top = P.y
    _box(P, 28, top, 150, 50, 'Loi n° 2005-020', GREY, 13, 'du 17 octobre 2005')
    _box(P, 242, top, 150, 50, 'Loi n° 2018-020', RED, 13, 'du 23 août 2018 : refonte')
    P.arrow(182, top - 25, 238, top - 25, RED, 2, 8); P.label('remplacée par', 210, top - 18, RED, 8.5)
    c.setStrokeColor(GREY); c.setLineWidth(1.5); c.line(36, top - 46, 170, top - 4)
    P.y = top - 64
    P.para("Objectifs : " + mark('liberté et loyauté de la concurrence') + ", " + mark('compétitivité des entreprises') + ", " + mark('bien-être des consommateurs') + ". Ne pas présenter la loi de 2005 comme le texte actuel.", size=10, gap=8)
    P.card('3 · La liberté des prix et ses limites', "En principe, les entreprises " + green('fixent leurs prix') + " selon le marché. Limites : règles sur les " + red('pratiques anticoncurrentielles') + ", réglementations sectorielles, mesures prévues en circonstances particulières.", ORANGE, bsize=10)


def p65(P):
    c = P.c
    P.pill('COURS 2 · 4e PARTIE · Loyale ou déloyale ?')
    P.section(4, 'La concurrence loyale', TEAL)
    P.para("Attirer la clientèle par des " + green('moyens conformes au droit') + " :", gap=6)
    for t in ['améliorer la qualité du produit', 'proposer un meilleur service', 'respecter les prix annoncés',
              'présenter honnêtement les marchandises', 'faire de la publicité sans tromper']:
        top = P.y
        c.setStrokeColor(GREEN); c.setLineWidth(2.2)
        c.line(36, top - 8, 41, top - 13); c.line(41, top - 13, 50, top - 2)
        P.para(t, x=60, w=330, size=10.5, gap=3)
    P.skip(6)
    P.card('Se démarquer : oui', "Le commerçant peut chercher à se démarquer de ses concurrents... " + red('sans procédés interdits') + ".", GREEN, bsize=10)
    P.section('II', 'La concurrence déloyale', RED)
    P.card('Définition', "Comportements " + red('contraires aux règles de loyauté') + " et susceptibles de porter atteinte aux intérêts d'un concurrent. Examiner les faits, les textes et les conditions de la responsabilité.", RED, bsize=10)
    P.subtitle('2 · Le dénigrement', PURPLE, 16)
    P.para("Discréditer les " + red('produits, le travail ou la personne') + " d'un concurrent.", size=10.5, gap=6)
    base = P.y - 80
    P.stick(70, base, RED); P.stick(350, base, BLUE, smile=False)
    P.label('commerçant A', 70, base - 12, RED, 10, 'Brush'); P.label('concurrent B', 350, base - 12, BLUE, 10, 'Brush')
    P.rrect(100, base + 46, 170, 30, RED, lw=1.8, r=14)
    P.label('« Ses produits sont dangereux ! »', 185, base + 57, RED, 9.5, 'Kalam')
    P.label('(fausses informations)', 185, base + 34, GREY, 9)
    P.arrow(250, base + 20, 316, base + 20, RED, 1.6, 7); P.label('clients détournés', 284, base + 6, RED, 9)
    P.y = base - 32
    P.postit('Nuance', "Le problème n'est pas de comparer des produits, mais le caractère déloyal du comportement, selon les conditions de la loi.", angle=-1)


def p66(P):
    c = P.c
    P.pill('COURS 2 · 4e PARTIE · Chap. II · Sections 3 et 4')
    P.section(3, 'La publicité trompeuse', TEAL)
    P.duo(('Publicité comparative', "Peut aider les consommateurs à " + green('comparer les offres') + ".", GREEN),
          ('Devient un problème', "Si elle " + red('manque de loyauté') + " ou " + red('induit le public en erreur') + ".", RED))
    # affiche
    top = P.y
    c.saveState(); c.translate(210, top - 60); c.rotate(-2)
    c.setFillColor(Color(0, 0, 0, 0.08)); c.rect(-120 + 3, -55 - 3, 240, 110, stroke=0, fill=1)
    c.setFillColor(WHITE); c.setStrokeColor(ORANGE); c.setLineWidth(2); c.rect(-120, -55, 240, 110, stroke=1, fill=1)
    c.setFillColor(ORANGE); c.setFont('Brush', 18); c.drawCentredString(0, 24, 'SEULS PRODUITS')
    c.drawCentredString(0, 4, 'AUTHENTIQUES DU MARCHÉ !')
    c.setFillColor(RED); c.setFont('Kalam', 9.5); c.drawCentredString(0, -18, 'les concurrents vendent des contrefaçons')
    c.setFillColor(GREY); c.setFont('Indie', 9); c.drawCentredString(0, -38, '... sans aucune preuve')
    c.restoreState()
    P.y = top - 132
    P.para("Une publicité doit respecter les règles applicables et " + red('ne pas induire le consommateur en erreur') + ".", size=10, gap=10)
    P.section(4, 'Le parasitisme', TEAL)
    P.card('Définition', "Profiter de la " + red('réputation') + ", des " + red('investissements') + " ou des " + red('efforts') + " d'une autre entreprise " + mark('sans supporter les mêmes coûts') + ".", PURPLE, bsize=10)
    top = P.y
    _box(P, 28, top, 160, 56, 'ENTREPRISE 1', BLUE, 13, 'campagne coûteuse, notoriété')
    _box(P, 232, top, 160, 56, 'ENTREPRISE 2', RED, 13, 'reprend ses éléments distinctifs')
    P.arrow(230, top - 28, 192, top - 28, RED, 1.8, 8)
    P.y = top - 70
    P.para("La qualification dépend des " + red('faits') + " et des " + red('critères juridiques') + " applicables.", size=10, gap=4)


def p67(P):
    c = P.c
    P.pill('COURS 2 · 4e PARTIE · Chap. II · Sections 5 et 6')
    P.section(5, 'Pratiques anticoncurrentielles', TEAL)
    P.duo(('Concurrence déloyale', "Atteinte aux " + blue("intérêts d'un concurrent") + " (dénigrement, parasitisme...).", BLUE),
          ('Anticoncurrentielle', "Objet ou effet de " + red('restreindre, fausser ou empêcher') + " la concurrence elle-même.", RED))
    P.subtitle('A · Les ententes', PURPLE, 16)
    P.para("Plusieurs entreprises " + red('coordonnent leur comportement') + " pour limiter la concurrence.", size=10.5, gap=6)
    top = P.y
    for i, k in enumerate([ORANGE, GREEN, PURPLE]):
        x = 60 + i * 60
        P.stick(x, top - 70, k, 0.8)
    P.rrect(36, top - 82, 192, 82, RED, fill=False, lw=1.6, r=40)
    P.label('fournisseurs', 120, top - 96, RED, 10, 'Brush')
    P.rrect(250, top - 56, 142, 40, RED, lw=2, r=10, ft=0.15)
    P.label('prix fixé ensemble :', 321, top - 32, RED, 9.5, 'Kalam'); P.label('1 seul prix pour tous', 321, top - 46, RED, 9.5, 'Kalam')
    P.arrow(230, top - 36, 248, top - 36, RED, 1.6, 6)
    P.y = top - 110
    P.subtitle('B · L\'abus de position dominante', PURPLE, 16)
    P.duo(('Position dominante', "Grande puissance économique sur un marché : " + green("pas automatiquement illégale") + ".", GREEN),
          ('Abus', "Imposer des conditions pour " + red('évincer injustement') + " les concurrents, si les conditions légales sont réunies.", RED))
    P.section(6, 'Les conséquences', TEAL)
    top = P.y
    for i, (t, k) in enumerate([('mesures administratives', BLUE), ('sanctions légales', RED), ('responsabilité civile', ORANGE)]):
        _box(P, 28 + i * 124, top, 116, 36, t, k, 11.5)
    P.y = top - 48
    P.para("Avant de conclure : identifier l'" + red('autorité compétente') + ", la " + red('procédure') + " et les " + red('conditions de preuve') + ".", size=10, gap=4)


def p68(P):
    c = P.c
    P.pill('COURS 2 · 4e PARTIE · Tableau comparatif')
    P.section('=', 'Du loyal à l\'interdit', TEAL)
    rows = [('Concurrence loyale', 'chercher des clients par des moyens licites', 'améliorer la qualité des produits', GREEN),
            ('Dénigrement', 'discréditer injustement un concurrent', 'diffuser de fausses accusations', ORANGE),
            ('Publicité trompeuse', "présenter une offre de manière à induire en erreur", 'annoncer une qualité inexistante', ORANGE),
            ('Parasitisme', 'profiter injustement des efforts d\'un concurrent', 'exploiter indûment sa réputation', ORANGE),
            ('Entente', 'coordonner des comportements pour restreindre la concurrence', 'fixer collectivement les prix', RED),
            ('Abus de position dominante', 'utiliser abusivement une puissance économique', 'évincer injustement des concurrents', RED)]
    # légende
    top = P.y
    for i, (t, k) in enumerate([('licite', GREEN), ('déloyal', ORANGE), ('anticoncurrentiel', RED)]):
        x = 40 + i * 120
        c.setFillColor(k); c.circle(x, top - 6, 5, stroke=0, fill=1)
        c.setFont('Kalam', 10); c.drawString(x + 10, top - 10, t)
    P.y = top - 28
    for t, d, ex, k in rows:
        top = P.y
        h = 74
        P.rrect(40, top - h, 352, h, k, lw=2, r=10)
        c.setFillColor(k); c.rect(28, top - h + 6, 6, h - 12, stroke=0, fill=1)
        c.setFont('Brush', 15); c.drawString(52, top - 20, t)
        P.y = top - 26
        P.para(d, x=52, w=330, size=10, gap=1)
        P.para('ex. : ' + ex, x=52, w=330, size=9.5, font='Indie', color=HexColor('#4a5070'), gap=0)
        P.y = top - h - 10
    P.arrow(20, 760, 20, P.y + 20, RED, 1.6, 8)


def p69(P):
    c = P.c
    P.pill('COURS 2 · 4e PARTIE · Cas pratique (fictif)')
    P.section('?', 'Une concurrence déloyale', TEAL)
    P.letter("Deux magasins vendent des " + mark('téléphones') + " à Toliara. Le magasin A publie sur les " + red('réseaux sociaux') + " que le magasin B vend " + red('uniquement des contrefaçons') + ", sans aucune preuve. Plusieurs clients annulent leurs commandes chez B.",
             title='Énoncé', tcolor=BLUE, angle=-0.4)
    top = P.y
    P.rrect(150, top - 96, 120, 96, BLUE, lw=2, r=14, ft=0.06)
    P.rrect(160, top - 76, 100, 60, BLUE, lw=1, r=4, ft=0.15)
    c.setFillColor(RED); c.setFont('Kalam', 8.5)
    c.drawCentredString(210, top - 36, 'Magasin B =')
    c.drawCentredString(210, top - 48, 'CONTREFAÇONS !')
    c.setFillColor(GREY); c.setFont('Indie', 8); c.drawCentredString(210, top - 62, '12 partages')
    P.label('magasin A', 90, top - 40, RED, 11, 'Brush'); P.arrow(116, top - 44, 146, top - 50, RED, 1.4, 6)
    P.label('commandes annulées', 335, top - 40, BLUE, 10, 'Brush'); P.arrow(274, top - 50, 310, top - 46, BLUE, 1.4, 6)
    P.y = top - 110
    _questions(P, ['La concurrence entre les deux magasins est-elle interdite ?', 'Quel comportement pose problème ?',
                   'Quel texte doit être consulté ?', 'Quels éléments le magasin B devrait-il conserver ?'])
    _corrige(P, [
        ('La concurrence', red('Non') + " : être concurrents n'est pas interdit."),
        ('Le comportement', "Diffuser des accusations qui " + red('discréditent injustement') + " le concurrent peut être déloyal (dénigrement)."),
        ('Le texte', "Loi n° 2018-020 du 23 août 2018 (refonte de la loi sur la concurrence) et autres règles pertinentes."),
        ('Les preuves', "Publications, " + red('captures des messages') + ", échanges avec les clients, éléments prouvant les conséquences."),
    ])
    _fondement(P, "loi n° 2018-020 du 23 août 2018. Qualification et recours se déterminent à partir des faits, des preuves et des textes.")


def p70(P):
    c = P.c
    P.pill("COURS 2 · 5e PARTIE · L'arbitrage commercial")
    P.section('I', "L'arbitrage commercial", TEAL)
    P.card('1 · Définition', "Les parties confient à " + red('un ou plusieurs arbitres') + " la mission de " + red('trancher leur litige') + ". Contrairement à une simple négociation, il aboutit à une " + mark('sentence arbitrale') + ".", BLUE)
    base = P.y - 112
    P.stick(60, base, ORANGE); P.stick(360, base, BLUE)
    P.label('entreprise', 60, base - 12, ORANGE, 10, 'Brush'); P.label('malgache', 60, base - 24, ORANGE, 9)
    P.label('société', 360, base - 12, BLUE, 10, 'Brush'); P.label('étrangère', 360, base - 24, BLUE, 9)
    P.rrect(150, base + 30, 120, 50, PURPLE, lw=2.2, r=10, ft=0.15)
    P.label('TRIBUNAL', 210, base + 60, PURPLE, 13, 'Brush'); P.label('ARBITRAL', 210, base + 44, PURPLE, 13, 'Brush')
    P.arrow(90, base + 40, 146, base + 50, ORANGE, 1.5, 6); P.arrow(330, base + 40, 274, base + 50, BLUE, 1.5, 6)
    P.arrow(210, base + 28, 210, base + 6, PURPLE, 1.6, 7); P.label('sentence', 210, base - 6, PURPLE, 10, 'Brush')
    P.label('litige sur le paiement + clause d\'arbitrage valable', 210, base + 96, INK, 9)
    P.y = base - 40
    P.card('2 · Les textes à Madagascar', "Le " + red('Code de procédure civile') + ", modifié notamment par la " + mark('loi n° 2001-022 du 9 avril 2003') + " (article 452 et suivants, arbitrage commercial international). Pour l'international : conventions applicables et règles choisies par les parties.", RED, bsize=10)
    P.subtitle('3 · Interne ou international ?', PURPLE, 16)
    P.duo(('Arbitrage interne', "Différend à caractère interne. Ex. : deux entreprises " + green('établies à Madagascar') + ", contrat de fourniture exécuté dans le pays.", GREEN),
          ('Arbitrage international', "Différend répondant aux " + orange("critères d'internationalité") + ". Ex. : fourniture de machines par une société étrangère.", ORANGE))
    P.para("Un simple élément étranger " + red('ne dispense pas') + " d'examiner les critères juridiques.", size=10, gap=4)


def p71(P):
    c = P.c
    P.pill("COURS 2 · 5e PARTIE · Chap. I · Sections 4 et 5")
    P.section(4, 'Clause ou compromis ?', TEAL)
    P.card('La clause compromissoire', "Disposition du " + red('contrat') + " : les parties conviennent de soumettre à l'arbitrage les différends " + red('qui pourraient naître') + ".", BLUE, bsize=10)
    P.letter("« Tout différend relatif à l'interprétation ou à l'exécution du présent contrat sera soumis à l'arbitrage, conformément aux règles applicables et aux modalités convenues entre les parties. »", title='Formulation (volontairement générale)', tcolor=BLUE, angle=-0.4)
    P.para("Une vraie clause précise si besoin :", size=10, gap=4)
    P.pills(["règlement d'arbitrage", 'siège', 'langue', "nombre d'arbitres", 'désignation'], BLUE)
    P.card('Le compromis d\'arbitrage', "Accord pour soumettre à l'arbitrage un différend " + red('déjà né') + ".", ORANGE, bsize=10)
    # frise
    top = P.y - 20
    c.setStrokeColor(INK); c.setLineWidth(1.8); c.line(36, top, 384, top)
    c.setFillColor(RED); c.circle(210, top, 7, stroke=0, fill=1)
    P.label('LITIGE', 210, top + 12, RED, 13, 'Brush')
    P.label('avant : clause compromissoire', 110, top - 18, BLUE, 10, 'Brush')
    P.label('après : compromis', 310, top - 18, ORANGE, 10, 'Brush')
    P.y = top - 38
    rows = [('Moment', 'avant la naissance du litige', 'après la naissance du litige'),
            ('Objet', "prévoir le recours à l'arbitrage", 'soumettre un différend existant'),
            ('Support', 'contrat commercial', 'accord distinct après le litige')]
    top = P.y
    P.rrect(28, top - 26 - 34 * 3, 364, 26 + 34 * 3, GREY, lw=1.4, r=8, ft=0.05)
    c.setFont('Brush', 13); c.setFillColor(BLUE); c.drawCentredString(184, top - 18, 'Clause compromissoire')
    c.setFillColor(ORANGE); c.drawCentredString(320, top - 18, 'Compromis')
    for i, (a, b, d) in enumerate(rows):
        y = top - 26 - i * 34
        c.setStrokeColor(tint(GREY, 0.6)); c.setLineWidth(0.6); c.line(30, y, 390, y)
        c.setFillColor(INK); c.setFont('KalamB', 10); c.drawString(36, y - 21, a)
        for x, t in [(184, b), (320, d)]:
            p = Paragraph(t, ParagraphStyle('t', fontName='Kalam', fontSize=9.5, leading=11, textColor=INK, alignment=TA_CENTER))
            _, ph = p.wrap(124, 40); p.drawOn(c, x - 62, y - 17 - ph / 2)
    P.y = top - 26 - 34 * 3 - 14


def p72(P):
    c = P.c
    P.pill("COURS 2 · 5e PARTIE · Chap. II · La procédure arbitrale")
    P.section('II', 'La procédure arbitrale', TEAL)
    P.card('1 · Le choix des arbitres', "Choisis par les parties dans les limites du droit et de la convention. Exigences : " + red('indépendance') + " et " + red('impartialité') + ".", PURPLE, bsize=10)
    P.subtitle('2 · Le déroulement', PURPLE, 16)
    steps = [('saisine du tribunal arbitral', BLUE), ('constitution du tribunal', GREEN), ('demandes et moyens de défense', ORANGE),
             ('communication et examen des preuves', PURPLE), ('audiences (si prévues ou nécessaires)', TEAL), ('clôture des débats', RED),
             ('prononcé de la sentence', GREEN)]
    for i, (t, k) in enumerate(steps):
        top = P.y
        x = 40 + (i % 2) * 24
        P.chip(i + 1, x, top - 10, k, 10)
        P.rrect(x + 16, top - 20, 300, 20, k, lw=1.5, r=10)
        c.setFillColor(k); c.setFont('Kalam', 10); c.drawString(x + 28, top - 14, t)
        P.y = top - 28
    P.para("Les modalités dépendent du droit applicable, de la convention et du règlement institutionnel éventuel.", size=9.5, gap=10)
    P.duo(('3 · La sentence', "Décision par laquelle le tribunal arbitral " + red('tranche le litige') + ". Elle produit les effets prévus par le droit applicable.", BLUE),
          ('4 · L\'exécution', "Si la partie ne s'exécute pas spontanément : " + red('démarches juridiques') + " (lieu de la sentence, droit applicable, conventions).", ORANGE))
    P.postit('Ne pas confondre', "Prononcer la sentence et pouvoir la faire exécuter matériellement sont deux choses différentes.", angle=1)


def p73(P):
    c = P.c
    P.pill("COURS 2 · 5e PARTIE · Avantages, limites, schéma n° 5")
    P.section(5, 'Avantages et limites', TEAL)
    P.duo(('Avantages', "&bull; arbitres " + green('compétents') + " dans le domaine<br/>&bull; procédure adaptée au différend<br/>&bull; " + green('confidentialité') + " possible<br/>&bull; utile dans les contrats internationaux<br/>&bull; choix du siège et de la langue", GREEN),
          ('Limites', "&bull; " + red('coût') + " parfois élevé<br/>&bull; convention valable nécessaire<br/>&bull; exécution difficile à l'étranger<br/>&bull; " + red('recours limités') + " contre la sentence<br/>&bull; déséquilibre possible dans la clause", RED))
    P.para("L'arbitrage " + red("n'est pas toujours préférable") + " à la justice étatique : tout dépend de la " + mark('valeur du contrat') + ", de la " + mark('nature du litige') + " et des " + mark('moyens des parties') + ".", size=10, gap=10)
    P.subtitle("Schéma n° 5 : le déroulement de l'arbitrage", PURPLE, 15)
    _vflow(P, [('DIFFÉREND COMMERCIAL', RED), ("CONVENTION D'ARBITRAGE VALABLE", BLUE), ('CONSTITUTION DU TRIBUNAL ARBITRAL', PURPLE),
               ('ÉCHANGE DES ARGUMENTS ET DES PREUVES', ORANGE), ('EXAMEN DU DIFFÉREND', TEAL), ('SENTENCE ARBITRALE', GREEN),
               ('EXÉCUTION VOLONTAIRE', GREEN)], x=82, bw=256, bh=28, gap=14, size=12)
    top = P.y
    c.setDash(3, 3); P.arrow(210, top - 2, 210, top - 22, INK, 1.4, 6); c.setDash()
    P.label('si nécessaire', 252, top - 14, GREY, 9)
    P.y = top - 24
    _vflow(P, [("PROCÉDURE D'EXÉCUTION SELON LE DROIT APPLICABLE", RED)], x=62, bw=296, bh=28, size=12)


def p74(P):
    c = P.c
    P.pill('COURS 2 · 5e PARTIE · Cas pratique (fictif)')
    P.section('?', 'Un litige international', TEAL)
    P.letter("Une entreprise malgache vend des " + mark('produits agricoles') + " à une société étrangère. Le contrat prévoit une " + red('clause compromissoire') + ". Après livraison, l'acheteur refuse de payer une partie du prix (marchandise non conforme, selon lui). Le vendeur veut saisir " + red('directement un tribunal étatique') + ".",
             title='Énoncé', tcolor=BLUE, angle=-0.4)
    _questions(P, ['Quel mode de règlement du litige est prévu ?', 'Que faut-il vérifier avant de saisir une juridiction ?',
                   'Quelles preuves les parties doivent-elles conserver ?', 'La sentence arbitrale est-elle nécessairement exécutée immédiatement ?'])
    _corrige(P, [
        ('Le mode prévu', "L'" + red('arbitrage') + ", sous réserve de la validité et de la portée de la clause."),
        ('Les vérifications', "La convention d'arbitrage, son " + red("champ d'application") + ", les règles de procédure, les conditions préalables à la saisine."),
        ('Les preuves', "Contrat, factures, documents de transport, " + red('certificats de qualité') + ", échanges, preuves de paiement."),
        ("L'exécution", red('Non') + " : elle peut nécessiter des démarches particulières selon le droit applicable."),
    ])
    _fondement(P, "Code de procédure civile (arbitrage), modifié notamment par la loi n° 2001-022 du 9 avril 2003, et conventions internationales applicables.")
    P.postit('Fin du cours 2', "Prochain cours : initiation au droit du travail malgache.", angle=-1)


PAGES = [p64, p65, p66, p67, p68, p69, p70, p71, p72, p73, p74]
