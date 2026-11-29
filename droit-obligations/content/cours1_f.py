"""Cours 1 : pages 34 à 43 (6e partie : cas pratiques ; 7e : exercices ; 8e : synthèse ; 9e : textes ; conclusion)."""
from engine.draw import *
from content.cours1_d import _box
from content.cours1_e import _vflow


def _case_head(P, n, title, color):
    P.pill(f'COURS 1 · 6e PARTIE · Cas pratique n° {n} (fictif)')
    P.section(n, title, color)


def _questions(P, qs, color=BLUE):
    P.subtitle('Questions', color, 14)
    for i, q in enumerate(qs):
        top = P.y
        P.chip(i + 1, 40, top - 8, color, 8)
        P.para(q, x=56, w=336, size=10, gap=3)
        P.y = min(P.y, top - 20)
    P.skip(6)


def _corrige(P, items, colors=(GREEN, ORANGE, PURPLE, BLUE)):
    P.subtitle('Corrigé', GREEN, 14)
    for i, (t, b) in enumerate(items):
        k = colors[i % len(colors)]
        top = P.y
        P.card(f'{i + 1} · {t}', b, k, x=40, w=352, tsize=13, bsize=10)
        P.chip(i + 1, 40, top - 4, k, 8)


def _fondement(P, text):
    P.para(col('Fondement juridique : ', RED) + text, size=9.5, gap=6)


def p34(P):
    c = P.c
    _case_head(P, 1, 'Le retard de livraison', TEAL)
    P.letter("Une entreprise de " + mark('Toliara') + " commande " + mark('200 sacs de ciment') + " à un fournisseur d'" + mark('Antananarivo') + ". Le contrat prévoit un prix total de " + red('7 000 000 ariary') + ", une livraison " + red('au plus tard le 10 novembre 2026') + " et le paiement du solde après livraison. Le " + red('20 novembre') + ", rien n'est livré : le fournisseur invoque des difficultés d'organisation.",
             title='Énoncé', tcolor=BLUE, angle=-0.4)
    # frise
    top = P.y - 12
    c.setStrokeColor(INK); c.setLineWidth(1.6); c.line(40, top, 380, top)
    c.setFillColor(tint(RED, 0.18)); c.rect(230, top - 5, 130, 10, stroke=0, fill=1)
    for x, t, s, k in [(60, 'commande', '', BLUE), (230, '10 nov.', 'date limite', GREEN), (360, '20 nov.', 'toujours rien', RED)]:
        c.setFillColor(k); c.circle(x, top, 5, stroke=0, fill=1)
        P.label(t, x, top + 10, k, 11, 'Brush'); P.label(s, x, top - 16, k, 8.5)
    P.label('10 jours de retard', 295, top - 30, RED, 10, 'Brush')
    P.y = top - 44
    _questions(P, ['Existe-t-il un contrat entre les parties ?', 'Quelle obligation le fournisseur devait-il exécuter ?',
                   'Peut-on constater une inexécution ?', "Quels recours l'acheteur peut-il envisager ?"])
    _corrige(P, [
        ("L'existence du contrat", "Oui si l'offre a été " + red('valablement acceptée') + " et si les " + red('conditions de validité') + " sont réunies."),
        ("L'obligation", "Livrer les " + red('200 sacs') + " dans le délai prévu."),
        ("L'inexécution", "Le 20 novembre, le délai est dépassé : " + red('retard de livraison') + ", sous réserve des stipulations et circonstances pertinentes."),
        ('Les recours', "Demander l'" + red('exécution') + " ; vérifier les clauses de retard, mise en demeure, force majeure, résolution ; " + red('dommages-intérêts') + " si un préjudice réparable est établi."),
    ])
    _fondement(P, "LTGO, effets des contrats, inexécution, responsabilité contractuelle.")


def p35(P):
    c = P.c
    _case_head(P, 2, 'Le consentement vicié', TEAL)
    P.letter("Un commerçant achète une " + mark('machine à jus de fruits') + ". Le vendeur affirme qu'elle produit " + red('500 bouteilles par jour') + " : c'est " + red('déterminant') + " pour l'achat. Après livraison, la capacité réelle est bien plus faible, et le vendeur " + red('le savait') + ". Le commerçant veut contester le contrat.",
             title='Énoncé', tcolor=BLUE, angle=0.4)
    # promis / réel
    top = P.y
    for i, (t, h, k) in enumerate([('promis : 500 / jour', 70, GREEN), ('réel : beaucoup moins', 22, RED)]):
        x = 90 + i * 150
        c.setFillColor(tint(k, 0.35)); c.setStrokeColor(k); c.setLineWidth(1.8)
        c.rect(x, top - 86, 60, h, stroke=1, fill=1)
        P.label(t, x + 30, top - 100, k, 10, 'Brush')
    c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(70, top - 86, 320, top - 86)
    P.label('le vendeur savait', 330, top - 30, RED, 10, 'Brush')
    P.arrow(330, top - 36, 300, top - 60, RED, 1.4, 6)
    P.y = top - 116
    _questions(P, ['Quel élément de formation du contrat pose problème ?', 'Quelle qualification juridique peut être envisagée ?', 'Le contrat est-il automatiquement nul ?'])
    _corrige(P, [
        ("L'élément concerné", "Le " + red('consentement') + " de l'acheteur : il s'est engagé sur une information déterminante."),
        ('La qualification', "Possible " + red('dol') + " si le vendeur a volontairement trompé l'acheteur ; l'" + red('erreur') + " sur une caractéristique essentielle peut aussi être examinée."),
        ('La validité', red('Pas automatiquement nul') + " : il faut établir les faits et les conditions légales. Preuves : contrat, messages, documents techniques, témoignages recevables."),
    ])
    _fondement(P, "LTGO, articles 67 à 74 (erreur, violence) et règles applicables au dol.")


def p36(P):
    c = P.c
    _case_head(P, 3, 'Le contrat oral', TEAL)
    P.letter("Deux commerçants conviennent " + red('oralement') + " de la vente de " + mark('100 cartons de savon') + " pour " + mark('2 500 000 ariary') + ". Le vendeur dit avoir tout livré ; l'acheteur reconnaît l'accord mais dit n'avoir reçu que " + red('60 cartons') + ". Aucun écrit signé.",
             title='Énoncé', tcolor=BLUE, angle=-0.4)
    # bulles
    base = P.y - 80
    P.stick(70, base, ORANGE); P.stick(350, base, BLUE)
    P.label('vendeur', 70, base - 12, ORANGE, 10, 'Brush'); P.label('acheteur', 350, base - 12, BLUE, 10, 'Brush')
    for (x, yy, t, k) in [(96, base + 62, "J'ai livré 100 cartons !", ORANGE), (194, base + 30, "Je n'en ai reçu que 60 !", BLUE)]:
        P.rrect(x, yy, 130, 26, k, lw=1.6, r=13)
        P.label(t, x + 65, yy + 9, k, 9.5, 'Kalam')
    P.label('Où sont les 40 cartons ?', 210, base + 4, RED, 13, 'Brush')
    P.y = base - 30
    _questions(P, ["L'absence d'écrit signifie-t-elle qu'il n'existe aucun contrat ?", 'Quel est le principal problème juridique ?', 'Comment les parties peuvent-elles établir les faits ?'])
    _corrige(P, [
        ("L'existence du contrat", red('Non') + " : certains contrats peuvent être formés oralement, sous réserve des exigences légales."),
        ('Le problème', "La " + red('preuve de la quantité') + " réellement livrée."),
        ('Les preuves', "Selon les règles de preuve : " + mark('bons de livraison') + ", factures, échanges écrits, reçus, témoignages... sans affirmer qu'ils seront toujours recevables ou suffisants."),
    ])
    _fondement(P, "LTGO, preuve des obligations civiles et actes sous seing privé.")


def p37(P):
    c = P.c
    _case_head(P, 4, 'La clause pénale', TEAL)
    P.letter("Une entreprise confie à un prestataire la création d'un " + mark('site internet') + " pour " + mark('4 000 000 ariary') + ". Le contrat prévoit une date de livraison et une " + red('pénalité de retard') + ". Le site arrive " + red('3 semaines en retard') + " (mauvaise organisation interne). Le client demande la pénalité.",
             title='Énoncé', tcolor=BLUE, angle=0.4)
    # écran d'ordinateur + calendrier
    top = P.y
    P.rrect(70, top - 74, 110, 66, BLUE, lw=2, r=6, ft=0.12)
    c.setStrokeColor(BLUE); c.setLineWidth(2); c.line(125, top - 74, 125, top - 86); c.line(105, top - 86, 145, top - 86)
    P.label('www', 125, top - 46, BLUE, 14, 'Brush')
    for i in range(3):
        P.rrect(230 + i * 44, top - 60, 36, 40, RED, lw=1.6, r=5, ft=0.12)
        P.label(f'S{i + 1}', 248 + i * 44, top - 45, RED, 13, 'Brush')
    P.label('3 semaines de retard', 296, top - 76, RED, 10, 'Brush')
    P.y = top - 104
    _questions(P, ['Quelle clause est concernée ?', 'Quels éléments faut-il vérifier ?', 'La pénalité est-elle nécessairement due ?'])
    _corrige(P, [
        ('La clause', "La " + red('clause pénale') + " prévue en cas de retard."),
        ('Les vérifications', "Rédaction de la clause, " + red('délai prévu') + ", mode de calcul, règles légales ; retard " + red('imputable au prestataire') + " ? circonstances particulières ?"),
        ("L'application", "Dépend du contrat et du régime applicable : " + red("la seule existence d'un retard") + " ne tranche pas toujours tout."),
    ])
    _fondement(P, "LTGO, inexécution, responsabilité contractuelle et conventions relatives à cette responsabilité.")


def p38(P):
    c = P.c
    P.pill("COURS 1 · 7e PARTIE · Exercices d'application")
    P.section(1, 'Questions de cours', TEAL)
    P.para("Répondez brièvement. " + col('(réponses : voir les pages du cours)', GREY, False), size=10, gap=8)
    qs = [("Définissez l'" + red('obligation') + ".", 'p. 7'), ("Différence entre " + red('créancier') + " et " + red('débiteur') + " ?", 'p. 7'),
          ("Les " + red('quatre conditions') + " de l'article 64 de la LTGO ?", 'p. 15'), ("Contrat " + red('synallagmatique') + " / " + red('unilatéral') + " ?", 'p. 14'),
          ("Qu'est-ce qu'un " + red('vice du consentement') + " ?", 'p. 16'), ("Utilité d'une " + red('clause de livraison') + " ?", 'p. 28'),
          ("Différence entre " + red('exécution') + " et " + red('inexécution') + " ?", 'p. 32'), ("Pourquoi conserver les " + red('preuves') + " d'une relation contractuelle ?", 'p. 36')]
    for i, (q, ref) in enumerate(qs):
        top = P.y
        P.chip(i + 1, 40, top - 8, BLUE, 9)
        P.para(q, x=58, w=290, size=10.5, gap=2)
        P.label(ref, 372, top - 12, GREY, 9)
        c.setStrokeColor(HexColor('#b8c6e6')); c.setLineWidth(0.8); c.setDash(2, 3)
        c.line(58, P.y - 6, 392, P.y - 6); c.setDash()
        P.y = min(P.y, top - 22) - 12
    P.skip(6)
    P.postit('Conseil', "Répondez d'abord sans regarder le cours, puis corrigez-vous en couleur : c'est la méthode la plus efficace pour mémoriser.")


def p39(P):
    c = P.c
    P.pill("COURS 1 · 7e PARTIE · Exercice 2")
    P.section(2, 'Vrai ou faux ?', TEAL)
    items = [
        ('Tous les contrats doivent obligatoirement être écrits.', False, "Certains se concluent sans écrit, mais des formalités sont parfois exigées."),
        ('Une personne peut être à la fois créancière et débitrice.', True, "Le vendeur est créancier du prix et débiteur de la livraison."),
        ('Un contrat valable respecte les conditions légales de formation.', True, "Les conditions de validité doivent être respectées."),
        ('Un retard de livraison peut constituer une inexécution.', True, "Examiner le délai, le contrat et les circonstances."),
        ("Toute erreur entraîne automatiquement la nullité.", False, "L'erreur doit satisfaire aux conditions légales."),
        ('Une clause peut écarter toutes les dispositions légales.', False, "Les clauses respectent les règles impératives."),
        ('Une prestation de services doit préciser la mission.', True, "Elle détermine les engagements de chacun."),
        ("La preuve d'un contrat reconnu peut poser problème.", True, "Désaccord possible sur le contenu ou l'exécution."),
    ]
    for i, (q, v, why) in enumerate(items):
        k = GREEN if v else RED
        top = P.y
        P.chip(i + 1, 40, top - 9, INK, 9)
        P.para(q, x=58, w=268, size=10.5, gap=1)
        P.para(why, x=58, w=268, size=9, color=HexColor('#5a6080'), font='Indie', gap=2)
        h = top - P.y
        tag = 'VRAI' if v else 'FAUX'
        P.rrect(336, top - 26, 56, 22, k, lw=2, r=11, ft=0.18)
        c.setFillColor(k); c.setFont('Brush', 14); c.drawCentredString(364, top - 20, tag)
        P.y = min(P.y, top - 30) - 8
    P.skip(4)
    P.card('Score', "Comptez vos bonnes réponses : " + green('7-8') + " parfait ; " + orange('5-6') + " revoir les points faibles ; " + red('moins de 5') + " relire les parties 1 et 2.", PURPLE, bsize=10)


def p40(P):
    c = P.c
    P.pill('COURS 1 · 8e PARTIE · Synthèse du cours')
    P.section(1, 'Les notions à retenir', TEAL)
    notions = [('Obligation', 'lien juridique entre un créancier et un débiteur', BLUE),
               ('Contrat', 'accord de volontés destiné à produire des effets juridiques', GREEN),
               ('Consentement', 'accord de volonté des parties', ORANGE),
               ('Capacité', 'aptitude juridique à contracter', PURPLE),
               ('Objet', "opération ou prestation sur laquelle porte le contrat", TEAL),
               ('Cause licite', "condition de la LTGO, à étudier selon le régime applicable", RED),
               ('Clause', "disposition qui précise un aspect de l'accord", BLUE),
               ('Inexécution', "non-respect d'une obligation contractuelle", RED),
               ('Responsabilité contractuelle', "permet d'obtenir réparation du préjudice né de l'inexécution, si les conditions légales sont réunies", ORANGE)]
    for t, d, k in notions:
        top = P.y
        tw = c.stringWidth(t, 'Brush', 13) + 18
        P.rrect(28, top - 20, tw, 20, k, lw=1.8, r=10, ft=0.18)
        c.setFillColor(k); c.setFont('Brush', 13); c.drawString(37, top - 15, t)
        P.arrow(28 + tw + 4, top - 10, 28 + tw + 20, top - 10, k, 1.4, 6)
        P.para(d, x=28 + tw + 26, w=364 - tw - 26, size=10, gap=0)
        P.y = min(P.y, top - 20) - 8

    P.section(2, 'Tableau récapitulatif', TEAL)
    rows = [('Obligation', 'engagement juridiquement reconnu', 'payer une dette'),
            ('Créancier', "peut réclamer l'exécution", 'le vendeur qui réclame le prix'),
            ('Débiteur', "doit exécuter l'obligation", "l'acheteur qui doit payer"),
            ('Vente', "échange d'un bien contre un prix", 'vente de marchandises'),
            ('Prestation', "réalisation d'un service", "création d'un site internet"),
            ('Consentement', 'accord de volonté', "acceptation d'une offre"),
            ('Dol', 'tromperie déterminante', 'cacher une caractéristique'),
            ('Clause pénale', 'sanction prévue à l\'avance', 'pénalité de retard'),
            ('Inexécution', 'obligation non respectée', 'marchandises non livrées'),
            ('Dommages-intérêts', "réparation d'un préjudice", "indemnisation d'une perte")]
    cols = [28, 118, 258, 392]
    top, rh = P.y, 19
    P.rrect(28, top - rh * (len(rows) + 1) - 4, 364, rh * (len(rows) + 1) + 4, GREY, lw=1.4, r=8, ft=0.05)
    for j, (h, k) in enumerate(zip(['Notion', 'Explication simple', 'Exemple'], [RED, BLUE, GREEN])):
        c.setFillColor(k); c.setFont('Brush', 13); c.drawString(cols[j] + 6, top - 15, h)
    for i, r in enumerate(rows):
        y = top - rh * (i + 2) + 5
        c.setStrokeColor(tint(GREY, 0.6)); c.setLineWidth(0.5); c.line(30, y + 13, 390, y + 13)
        c.setFont('KalamB', 9); c.setFillColor(INK); c.drawString(cols[0] + 6, y, r[0])
        c.setFont('Kalam', 9); c.drawString(cols[1] + 6, y, r[1])
        c.setFont('Indie', 9); c.setFillColor(HexColor('#4a5070')); c.drawString(cols[2] + 6, y, r[2])
    for x in cols[1:3]:
        c.setStrokeColor(tint(GREY, 0.6)); c.line(x, top - 2, x, top - rh * (len(rows) + 1))
    P.y = top - rh * (len(rows) + 1) - 16


def p41(P):
    c = P.c
    P.pill('COURS 1 · 8e PARTIE · Les 3 schémas essentiels')
    P.section(3, 'Les schémas à savoir refaire', TEAL)

    def chain(title, steps, color):
        P.subtitle(title, color, 15)
        x, y = 28, P.y
        for i, (t, k) in enumerate(steps):
            tw = c.stringWidth(t, 'Kalam', 9) + 16
            if x + tw > 392:
                x = 28; y -= 36
            P.rrect(x, y - 22, tw, 22, k, lw=1.7, r=8)
            c.setFillColor(k); c.setFont('Kalam', 9); c.drawCentredString(x + tw / 2, y - 15, t)
            x += tw
            if i < len(steps) - 1:
                if x + 22 > 392:
                    x = 28; y -= 36
                else:
                    P.arrow(x + 3, y - 11, x + 17, y - 11, INK, 1.3, 6); x += 20
        P.y = y - 40

    chain('Schéma 1 · Formation du contrat', [('Négociation', ORANGE), ('Offre', BLUE), ('Acceptation', GREEN),
          ('Rencontre des volontés', PURPLE), ('Vérification des conditions de validité', RED), ('Exécution', TEAL)], TEAL)
    chain('Schéma 2 · Structure du contrat', [('Parties', BLUE), ('Objet', GREEN), ('Prix', ORANGE), ('Délais', RED),
          ('Paiement', TEAL), ('Clauses particulières', ORANGE), ('Formalités requises', PURPLE)], PURPLE)
    chain('Schéma 3 · Inexécution du contrat', [('Contrat valable', TEAL), ('Obligation non respectée', RED),
          ('Examen du contrat et de la loi', PURPLE), ('Recherche du recours approprié', BLUE),
          ('Exécution, fin du contrat ou réparation', GREEN)], RED)
    P.postit('Astuce de révision', "Refaites ces trois schémas de mémoire sur une feuille blanche, puis comparez avec les pages 20, 30 et 33. Recommencez jusqu'à ne plus faire d'erreur.", angle=-1)

    P.section(4, 'Les 4 questions du juriste', TEAL)
    qs = [(['Comment le contrat', "s'est-il formé ?"], BLUE), (['Quelles obligations', 'pour chaque', 'partie ?'], GREEN),
          (['A-t-il été', 'correctement', 'exécuté ?'], ORANGE), (['Quels recours', 'en cas de', 'difficulté ?'], RED)]
    top = P.y
    for i, (lines, k) in enumerate(qs):
        x = 28 + i * 93
        P.rrect(x, top - 70, 85, 70, k, lw=2, r=10)
        P.chip(i + 1, x + 42, top - 14, k, 9)
        c.setFillColor(k); c.setFont('Kalam', 8.5)
        for j, ln in enumerate(lines):
            c.drawCentredString(x + 42, top - 36 - j * 11, ln)
        if i < 3: P.arrow(x + 86, top - 32, x + 92, top - 32, INK, 1.2, 5)
    P.y = top - 84
    P.para("Ces quatre questions sont le " + red("fil conducteur de l'analyse juridique") + " d'un contrat d'affaires.", size=10, gap=4)


def p42(P):
    c = P.c
    P.pill('COURS 1 · 9e PARTIE · Les textes juridiques à connaître')
    P.section('§', 'Les textes à connaître', TEAL)
    P.card('Attention', "Ne pas attribuer toutes les règles à " + red('un seul texte') + " : la LTGO pose les règles générales, mais certains contrats relèvent de " + red('dispositions spéciales') + ".", RED, bsize=10)
    P.card('1 · Loi n° 66-003 du 2 juillet 1966 (LTGO)', "Référence principale du cours. Modifiée notamment par la " + mark('loi n° 2015-036 du 3 février 2016') + " : consulter une " + red('version consolidée') + ".", BLUE, bsize=10)
    P.pills(['obligation', 'actes juridiques', 'formation', 'validité', 'effets', 'inexécution', 'responsabilité contractuelle', 'preuve'], BLUE)
    P.card('2 · Le Code civil malgache', "Dispositions sur les contrats et obligations ; attention aux " + red('anciennes dispositions conservées') + " et à leur articulation avec la LTGO.", GREEN, bsize=10)
    P.card('3 · Sociétés commerciales', "Loi n° 2003-036 du 30 janvier 2004 : constitution, représentation, " + red('pouvoirs des dirigeants') + " (vérifier les textes modificatifs).", PURPLE, bsize=10)
    P.card('4 · Les lois spéciales', "Selon le contrat :", ORANGE, bsize=10)
    P.pills(['bail commercial', 'transport', 'travail', 'banque', 'assurance', 'consommation', 'marchés publics', 'sociétés'], ORANGE)
    P.letter("La théorie générale des obligations " + mark('ne déroge pas') + " aux lois spéciales, aux règles des contrats spéciaux et aux règles ou usages des relations commerciales.", title='Article 10 de la loi n° 66-003', tcolor=RED, angle=-0.5)
    # méthode en 3 temps
    top = P.y
    steps = [('1. Type de contrat', BLUE), ('2. Règle générale', GREEN), ('3. Règle spéciale ?', RED)]
    for i, (t, k) in enumerate(steps):
        _box(P, 28 + i * 126, top, 112, 34, t, k, 12)
        if i < 2: P.arrow(28 + i * 126 + 114, top - 17, 28 + (i + 1) * 126 - 2, top - 17, INK, 1.4, 6)
    P.y = top - 46


def p43(P):
    c = P.c
    P.pill('COURS 1 · Conclusion générale')
    P.section('C', 'Conclusion', TEAL)
    P.para("Le droit des contrats et des obligations est une " + red("base essentielle du droit des affaires") + ". Il explique :", gap=8)
    _vflow(P, [('comment les engagements NAISSENT', BLUE), ('comment ils doivent être EXÉCUTÉS', GREEN),
               ("les conséquences de leur INEXÉCUTION", RED)], x=62, bw=296, bh=36, gap=20, size=14)
    P.skip(16)
    # trois textes articulés
    P.subtitle('À Madagascar : trois sources à articuler', PURPLE, 15)
    top = P.y
    cx = 210
    P.rrect(cx - 72, top - 50, 144, 50, RED, lw=2.4, r=25, ft=0.2)
    P.label('LTGO 1966', cx, top - 24, RED, 15, 'Brush'); P.label('texte central', cx, top - 38, RED, 9)
    _box(P, 28, top - 70, 110, 40, 'Code civil', GREEN, 13)
    _box(P, 282, top - 70, 110, 40, 'Lois spéciales', ORANGE, 13)
    P.arrow(140, top - 84, cx - 60, top - 46, GREEN, 1.6, 7); P.arrow(280, top - 84, cx + 60, top - 46, ORANGE, 1.6, 7)
    P.y = top - 124
    P.subtitle('Un contrat bien préparé...', PURPLE, 15)
    P.pills(['identifie les contractants', "définit l'objet", 'précise prix et délais', "organise les difficultés d'exécution"], TEAL)
    P.postit('Le mot de la fin', "Apprenez à partir de situations concrètes. Pour chaque contrat : formation, obligations, exécution, recours. Fin du cours 1 : place au droit commercial malgache !", angle=-1.2)


PAGES = [p34, p35, p36, p37, p38, p39, p40, p41, p42, p43]
