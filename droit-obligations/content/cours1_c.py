"""Cours 1 : pages 18 à 20 (2e partie, chapitre II : les étapes de formation du contrat)."""
from engine.draw import *


def p18(P):
    """Sections 1 et 2 : la négociation et l'offre."""
    c = P.c
    P.pill('COURS 1 · 2e PARTIE · Chap. II · Sections 1 et 2')
    P.section('II', 'Étapes de formation du contrat', TEAL)

    P.subtitle('1 · La négociation', PURPLE, 16)
    P.para("Phase pendant laquelle les parties " + red('discutent') + " des conditions de leur futur accord. Elles peuvent notamment négocier :", gap=4)
    P.pills(['le prix', 'la quantité', 'la qualité', 'les délais', 'le mode de paiement', 'les garanties', 'les conditions de livraison'], ORANGE)

    # illustration : Toliara <-> Antananarivo
    base = P.y - 86
    P.stick(52, base, BLUE, 1.0); P.stick(368, base, ORANGE, 1.0)
    P.label('Entreprise', 52, base - 12, BLUE, 8.5); P.label('de Toliara', 52, base - 22, BLUE, 8.5)
    P.label('Fournisseur', 368, base - 12, ORANGE, 8.5); P.label("d'Antananarivo", 368, base - 22, ORANGE, 8.5)
    for i, tx in enumerate(['le prix', 'le transport', 'le règlement']):
        y = base + 62 - i * 22
        P.arrow(210, y, 118, y, BLUE, 1.3, 6); P.arrow(210, y, 302, y, ORANGE, 1.3, 6)
        P.label(tx, 210, y + 4, INK, 9)
    P.label("1 000 bouteilles d'huile", 210, base - 14, TEAL, 10, 'Brush')
    P.y = base - 38

    P.card('Attention', "À cette étape, il faut distinguer les " + red('simples discussions') + " d'un " + red('engagement juridiquement formé') + ". Tout dépend des échanges intervenus et des règles applicables.", RED, bsize=10)

    P.subtitle("2 · L'offre", PURPLE, 16)
    P.card('Définition', "Proposition de contracter qui présente " + red('les éléments nécessaires') + " pour que le destinataire puisse l'accepter.", BLUE, bsize=10.5)
    P.letter("« Je vous propose de vous vendre " + mark('500 sacs de ciment') + " à " + mark('32 000 ariary le sac') + ", livraison comprise à " + mark('Toliara') + ", pour une livraison " + mark('au plus tard le 15 novembre') + ". »",
             title='Un fournisseur écrit à un commerçant', tcolor=BLUE)
    P.para("Selon son contenu et les circonstances, cette proposition peut constituer une " + red('offre contractuelle') + ".", size=10, gap=4)


def p19(P):
    """Sections 3 et 4 : l'acceptation et la conclusion du contrat."""
    c = P.c
    P.pill('COURS 1 · 2e PARTIE · Chap. II · Sections 3 et 4')
    P.section('II', 'Acceptation et conclusion', TEAL)

    P.subtitle("3 · L'acceptation", PURPLE, 16)
    P.para("Manifestation de volonté par laquelle le " + red('destinataire accepte') + " l'offre.", gap=10)
    P.duo(('Il accepte', "Le commerçant répond qu'il accepte les conditions proposées : " + red('les volontés peuvent se rencontrer') + ".", GREEN),
          ('Il marchande', "Il accepte uniquement à un prix inférieur : sa réponse peut être une " + red('nouvelle proposition') + ", pas une acceptation pure et simple.", ORANGE))
    P.eq3(['OFFRE'], ['ACCEPTATION'], ['RENCONTRE', 'DES VOLONTÉS'], BLUE, GREEN, PURPLE)

    P.subtitle('4 · La conclusion du contrat', PURPLE, 16)
    P.card('Quand le contrat se forme-t-il ?', "Lorsque les " + red('volontés se rencontrent') + " conformément aux règles applicables " + mark('et') + " que les " + red('conditions de validité') + " sont réunies.", GREEN, bsize=10.5)
    P.eq3(['RENCONTRE', 'DES VOLONTÉS'], ['CONDITIONS', 'DE VALIDITÉ'], ['CONTRAT', 'FORMÉ'], PURPLE, ORANGE, GREEN)
    P.para("Il faut néanmoins vérifier les exigences particulières relatives à :", size=10, gap=4)
    P.pills(['la forme', 'la capacité', 'la représentation', 'les contrats concernés'], RED)
    P.postit('À retenir', "Une réponse qui change les conditions (par exemple le prix) n'est pas une acceptation pure et simple : c'est une nouvelle proposition.")


def p20(P):
    """Schéma n° 1 : les étapes de formation du contrat (à reproduire au tableau)."""
    c = P.c
    P.pill('COURS 1 · SCHÉMA N° 1 · à reproduire au tableau')
    P.section(1, 'Les étapes de formation', TEAL)
    steps = [
        ('NÉGOCIATION', 'les parties discutent des conditions', ORANGE),
        ('OFFRE', 'proposition de contracter', BLUE),
        ('ACCEPTATION', "le destinataire accepte l'offre", GREEN),
        ('RENCONTRE DES VOLONTÉS', 'conformément aux règles applicables', PURPLE),
        ('VÉRIFICATION DES CONDITIONS DE VALIDITÉ', 'forme, capacité, représentation, contrat concerné', RED),
        ('CONTRAT VALABLE', '', TEAL),
        ('EXÉCUTION DES OBLIGATIONS', '', GREEN),
    ]
    bw, bh, gap = 220, 46, 26
    x = 36
    for i, (tx, note, k) in enumerate(steps):
        top = P.y
        P.rrect(x, top - bh, bw, bh, k, lw=2.4, r=11)
        p = Paragraph(tx, ParagraphStyle('t', fontName='Brush', fontSize=15, leading=16, textColor=k, alignment=TA_CENTER))
        _, ph = p.wrap(bw - 16, 200)
        p.drawOn(c, x + 8, top - bh / 2 - ph / 2)
        P.chip(i + 1, x - 2, top - 4, k, 8)
        if note:
            n = Paragraph(note, ParagraphStyle('n', fontName='Indie', fontSize=9.5, leading=12, textColor=INK))
            _, nh = n.wrap(120, 200)
            n.drawOn(c, x + bw + 14, top - bh / 2 - nh / 2)
        P.y = top - bh
        if i < len(steps) - 1:
            P.arrow(x + bw / 2, P.y - 2, x + bw / 2, P.y - gap + 3, k, 2, 8)
            P.y -= gap

    P.skip(22)
    P.card('Question', "À quel moment les parties sont-elles " + red('juridiquement engagées') + " ?", ORANGE, bsize=11)
    P.card('Réponse', "Lorsque le contrat est " + red('formé') + " conformément aux règles applicables. Il faut notamment déterminer si " + mark("l'offre a été valablement acceptée") + " et si " + mark('les conditions de validité') + " sont réunies.", GREEN, bsize=10.5)


PAGES = [p18, p19, p20]
