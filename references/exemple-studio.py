# EXEMPLE — style studio (design.json : {"style": "studio"} ; marche aussi tel quel en "halo" ou "ciel").
# Intro de 40 s sur la voix « Vous codez avec Claude Code… ». Une idée à la fois, le texte s'écrit au rythme de la voix,
# un mot-clé par phrase (*mot*), des scènes 3D entre les phrases, jamais 3 phrases de suite. Images : assets/img/…
# Lire references/scenes-studio.md pour tous les réglages.
CARTES = [("img/c0.jpg", ""), ("img/e0.jpg", ""), ("img/c1.jpg", ""), ("img/e1.jpg", ""), ("img/c3.jpg", ""), ("img/e2.jpg", ""), ("img/c5.jpg", "")]
SHOTS = [
    dict(at="Vous codez avec", kind="arc", images=CARTES, format="paysage", titre="En plein *projet…*", titre_at="plein"),
    dict(at="et là, bloqué", kind="phrase", texte="Et là… *bloqué.*"),
    dict(at="Limite atteinte", kind="phrase", texte="*Limite* atteinte.", sous="Plus de ~crédits.~", sous_at="Plus"),
    dict(at="Et pour continuer", kind="chiffre", etiquette="Pour continuer", parties=[("20 $", "20"), ("– 100 $", "100")], sous="par mois", sous_at="mois"),
    dict(at="Mais aujourd'hui", kind="phrase", texte="Aujourd'hui, on ne va / payer *rien du tout.*"),
    dict(at="Imaginez une réserve", kind="chiffre", etiquette="Imaginez", valeur="10 000 000 000", taille=190, couleur="encre", at_word="milliards",
         sous="tokens *gratuits* chaque mois", sous_at="tokens"),
    dict(at="branchée directement", kind="capture3d", image="img/c0.jpg", incline="gauche", titre="Branchée sur / Claude *Code*", titre_at="sur",
         cadres=[(18, 24, 64, 12, "Code")]),
    dict(at="Plus de pause", kind="phrase", texte="Plus de ~pause,~ plus de ~blocage~ / sans *limite.*"),
    dict(at="Dans cette vidéo", kind="cubes", titre="La méthode *complète*",
         items=[("recherche", "La *méthode*", "méthode"), ("terminal", "Étape par *étape*", "étape"), ("check", "100 % *gratuit*", "100")]),
    dict(at="sans aucun abonnement", kind="comparatif", gauche=("Abonnement", "100 $", "par mois", "argent", "sans"),
         droite=("Cette méthode", "0 $", "sans abonnement", "check", "abonnement"), signe="fleche", signe_at="abonnement"),
    dict(at="Mais attention", kind="phrase", texte="*Attention*", taille=180, sous="si vous sautez une seule étape, ça ne marchera pas.", sous_at="si"),
    dict(at="Alors restez bien", kind="phrase", texte="Restez jusqu'à la *fin.*"),
    dict(at="Allez, on passe", kind="fin", texte="On passe à *l'écran*", taille=150, sous="et on active tout ça en direct", sous_at="active",
         images=["img/c0.jpg", "img/e0.jpg", "img/c2.jpg", "img/e1.jpg", "img/c4.jpg", "img/c6.jpg"]),
]
