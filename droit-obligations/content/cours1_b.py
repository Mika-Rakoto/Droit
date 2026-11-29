"""Cours 1 : pages 16 et 17 (2e partie, chap. I, sections 3 à 6)."""
from engine.draw import *


def p16(P):
    """Section 3 : le consentement des parties et ses trois vices."""
    c = P.c
    P.pill('COURS 1 · 2e PARTIE · Chap. I · Section 3')
    P.section(3, 'Le consentement des parties', TEAL)
    P.card('Définition', "Le consentement est l'" + mark(red('accord de volonté')) + " des parties sur le contrat qu'elles souhaitent conclure. "
           "Il doit respecter les exigences légales et ne pas être obtenu par un procédé qui " + red('vicie la volonté') + ". "
           + blue('Art. 67 :') + " le contrat se forme par la rencontre des volontés.", RED, bsize=10)

    P.subtitle('Les 3 vices du consentement', PURPLE, 16)

    h = P.card("A · L'erreur", "Se tromper sur un élément de la situation ou du contrat. " + red('Toute erreur') + " n'annule pas automatiquement le contrat. "
           + blue('Ex. :') + " une entreprise achète une machine en croyant qu'elle a une capacité de production particulière, alors que cette caractéristique essentielle fait défaut.",
           BLUE, bsize=10, advance=False)
    P.y -= h + 8
    P.para("Art. 70 : elle vicie la volonté si elle est…", size=9.5, gap=4, x=34)
    P.pills(['déterminante', 'sur un élément essentiel', 'non inexcusable'], BLUE)

    h = P.card('B · La violence', "Obtenir le consentement par une " + red('contrainte injuste') + ". " + blue('Ex. :') + " un fournisseur menace injustement un commerçant "
           "pour l'obliger à signer un engagement qu'il n'aurait pas accepté librement.", ORANGE, bsize=10, advance=False)
    P.y -= h + 8
    P.para("Art. 73 : la loi envisage notamment la violence…", size=9.5, gap=4, x=34)
    P.pills(['physique', 'pécuniaire', 'morale'], ORANGE)

    P.card('C · Le dol', "Des " + red('manœuvres') + " ou une " + red('tromperie') + " qui ont déterminé le consentement d'une partie. " + blue('Ex. :') + " un vendeur dissimule "
           "volontairement une information essentielle sur une machine pour pousser l'acheteur à conclure.", GREEN, bsize=10)
    P.para("La qualification juridique dépend des " + red('faits') + " et des conditions prévues par les textes applicables.", size=9.5, gap=12)
    P.postit('Pour ne pas confondre', "Erreur = je me trompe. Violence = on me force. Dol = on me trompe exprès.")
    P.para('Références : LTGO, articles 67 à 74, à lire dans leur ensemble.', size=9, color=GREY, font='Indie')


def p17(P):
    """Sections 4, 5 et 6 : l'objet, la cause licite, la forme du contrat."""
    c = P.c
    P.pill('COURS 1 · 2e PARTIE · Chap. I · Sections 4 à 6')
    P.section(4, "L'objet du contrat", TEAL)
    P.para("L'objet, c'est " + red("l'opération") + " et les " + red('prestations promises') + ". Il doit respecter le droit applicable : être " + mark('déterminé') + " et " + mark('licite') + ".", gap=10)
    P.duo(('Objet correct', "200 sacs de riz de qualité déterminée, à un prix convenu : on peut identifier ce qui est promis.", GREEN),
          ('Objet à problème', "Description imprécise (difficultés à l'exécution) ou marchandise dont le commerce est interdit.", RED))

    P.section(5, 'La cause licite', TEAL)
    P.para("La LTGO la cite parmi les conditions de validité. À retenir : on examine la " + red('justification juridique') + " de l'engagement et le " + red("but de l'opération") + ".", gap=6)
    P.bullets([blue('Ex. :') + " un contrat ne peut pas organiser une opération destinée à contourner une interdiction légale.",
               red('Attention :') + " la cause n'est pas le simple " + red('motif personnel') + " d'une partie."], color=TEAL, size=10)
    P.skip(4)

    P.section(6, 'La forme du contrat', TEAL)
    P.para(blue('Art. 64 :') + " la validité peut dépendre de formes prévues par la loi. En pratique, les contrats d'affaires sont souvent " + red('écrits') + " : on précise les engagements et on facilite la preuve.", gap=10)
    top = P.y
    items = ["l'identité des parties", "l'objet de l'accord", 'le prix ou la rémunération', 'les modalités de paiement',
             "les délais d'exécution", 'les obligations de chaque partie', 'la date et les signatures, selon les exigences applicables']
    h = 40 + len(items) * 19
    c.setFillColor(WHITE); c.setStrokeColor(GREY); c.setLineWidth(1.6)
    c.roundRect(28, top - h, 364, h, 6, stroke=1, fill=1)
    c.setFillColor(GREEN); c.setFont('Brush', 14); c.drawString(42, top - 24, 'Un contrat écrit devrait indiquer :')
    for i, it in enumerate(items):
        y = top - 48 - i * 19
        c.setStrokeColor(GREEN); c.setLineWidth(2)
        pth = c.beginPath(); pth.moveTo(42, y + 4); pth.lineTo(47, y - 1); pth.lineTo(57, y + 10)
        c.drawPath(pth, stroke=1, fill=0)
        c.setFillColor(INK); c.setFont('Kalam', 10); c.drawString(66, y, it)
    P.y = top - h - 16
    P.postit('Intérêt pratique', "Une entreprise qui commande régulièrement à un fournisseur a intérêt à formaliser les conditions de vente dans un contrat ou des documents cohérents.")


PAGES = [p16, p17]
