# EXEMPLE DE RÉFÉRENCE « FIL ROUGE » MontageFlow : intro « Claude Code gratuit » (40 s, style crème).
# À étudier pour : objets qui reviennent et évoluent (terminal, cartes d'étapes), titres de scène, badges,
# et deux scènes sur mesure (CABLE, ABO) écrites en HTML/CSS/GSAP avec {id} et @mot.
# design.json : {"style": "creme"}   Voix off : ElevenLabs, texte calé avec scripts/aligner.py.
#
# Voix off (script.txt) :
#   Vous codez avec Claude Code, vous êtes en plein dans votre projet… et là, bloqué. Limite atteinte. Plus 
#   de crédits. Et pour continuer, on vous demande de payer entre 20 et 100 dollars par mois.
#   
#   Mais aujourd'hui, on ne va rien payer du tout.
#   
#   Imaginez une réserve de plus de 10 milliards de tokens gratuits chaque mois, branchée directement sur votre 
#   Claude Code. Plus de pause, plus de blocage : vous codez sans limite.
#   
#   Dans cette vidéo, je vous montre la méthode complète, étape par étape, pour faire tourner Claude Code 
#   100 % gratuitement, sans aucun abonnement.
#   
#   Mais attention : si vous sautez une seule étape, ça ne marchera pas. Alors restez bien jusqu'à la fin.
#   
#   Allez, on passe à l'écran et on active tout ça en direct.

ETAPES = [("Installer", "installer"), ("Connecter", "connecter"), ("Configurer", "configurer"), ("Lancer", "lancer")]

CABLE = dict(
    html='''<div class="sc-win" id="{id}tok" style="left:180px;top:300px;width:400px;height:360px"><div class="sc-bar"><i></i><i></i><i></i><span>Tokens</span></div>
  <div class="sc-coin" id="{id}coin"><b>10 Md</b><small>TOKENS GRATUITS</small></div></div>
<svg class="sc-cable" viewBox="0 0 1920 1080"><path id="{id}cab" d="M580 480 C 760 480, 760 400, 880 430 S 980 500, 1060 470" pathLength="1000" stroke-dasharray="1000" stroke-dashoffset="1000"/></svg>
<div class="sc-win" id="{id}cc" style="left:1060px;top:260px;width:700px;height:420px"><div class="sc-bar"><i></i><i></i><i></i><span>Claude Code</span></div>
  <div class="sc-body"><p id="{id}l1">&gt; claude</p><p class="ok" id="{id}l2">✓ Réserve de tokens branchée</p><p class="ok" id="{id}l3">✓ Prêt à coder</p></div>
  <div class="sc-led" id="{id}led">CONNECTÉ</div></div>''',
    css='''.sc-win{position:absolute;background:#FFFBF4;border-radius:30px;box-shadow:0 34px 80px rgba(242,138,26,.22),0 0 0 3px rgba(242,138,26,.38)}
.sc-bar{height:56px;display:flex;align-items:center;gap:10px;padding:0 22px;border-bottom:2px solid rgba(242,138,26,.18)}
.sc-bar i{width:14px;height:14px;border-radius:50%;background:#FF5F57}.sc-bar i:nth-child(2){background:#FEBC2E}.sc-bar i:nth-child(3){background:#28C840}
.sc-bar span{margin-left:20px;padding:3px 18px;border-radius:999px;background:#fff;border:2px solid rgba(242,138,26,.35);font:700 21px "Bricolage Grotesque";color:#3A2314}
.sc-coin{margin:50px auto 0;width:280px;height:200px;border-radius:26px;background:linear-gradient(160deg,#FBBF3C,#F28A1A);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#3A2314;box-shadow:inset 0 -8px 0 rgba(0,0,0,.08)}
.sc-coin b{font:800 86px/1 "Bricolage Grotesque";letter-spacing:-.03em}.sc-coin small{margin-top:10px;font:800 18px "Bricolage Grotesque";letter-spacing:.2em}
.sc-cable{position:absolute;inset:0;width:1920px;height:1080px;overflow:visible}.sc-cable path{fill:none;stroke:#C2651A;stroke-width:12;stroke-linecap:round}
.sc-body{padding:36px 44px;font:500 34px/1.7 "JetBrains Mono",monospace;color:#3A2314}.sc-body p{margin:0}.sc-body .ok{color:#2B8A3E}
.sc-led{position:absolute;right:30px;bottom:26px;padding:8px 20px;border-radius:999px;background:#2B8A3E;color:#fff;font:800 20px "Bricolage Grotesque";letter-spacing:.12em}''',
    js='''tl.fromTo("#{id}tok",{opacity:0,x:-60},{opacity:1,x:0,duration:.4,ease:"power3.out"},@debut);
tl.fromTo("#{id}cc",{opacity:0,x:60},{opacity:1,x:0,duration:.4,ease:"power3.out"},@debut+.1);
tl.to("#{id}cab",{attr:{"stroke-dashoffset":0},duration:.7,ease:"power2.inOut"},@branchée);
gsap.set(["#{id}l2","#{id}l3","#{id}led"],{opacity:0});
tl.fromTo("#{id}l2",{opacity:0,x:20},{opacity:1,x:0,duration:.25},@directement+.2);
tl.fromTo("#{id}l3",{opacity:0,x:20},{opacity:1,x:0,duration:.25},@Claude);
tl.fromTo("#{id}led",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"},@Code);
tl.fromTo("#{id}coin",{scale:1},{scale:1.06,duration:.25,yoyo:true,repeat:1},@branchée+.6);''',
    sons=[("whoosh", "branchée"), ("ding", "Code")])

ABO = dict(
    html='''<div class="sc-card" id="{id}c"><div class="sc-cb"></div><div class="sc-ct">Abonnement<br>mensuel</div><div class="sc-pr">20 à 100 $ / mois</div></div>
<svg class="sc-cut" viewBox="0 0 1920 1080"><path id="{id}x" d="M720 760 L1200 300" pathLength="1000" stroke-dasharray="1000" stroke-dashoffset="1000"/></svg>
<div class="sc-ok" id="{id}ok">0 $ · SANS ABONNEMENT</div>''',
    css='''.sc-card{position:absolute;left:740px;top:260px;width:440px;height:500px;border-radius:34px;background:#FFFBF4;box-shadow:0 34px 80px rgba(242,138,26,.22),0 0 0 3px rgba(242,138,26,.38);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px}
.sc-cb{width:170px;height:110px;border-radius:18px;background:#3A2314;box-shadow:inset 0 24px 0 #5a3a22}
.sc-ct{font:800 50px/1.05 "Bricolage Grotesque";color:#3A2314;text-align:center}.sc-pr{font:700 28px "Bricolage Grotesque";color:#C2651A}
.sc-cut{position:absolute;inset:0;width:1920px;height:1080px}.sc-cut path{fill:none;stroke:#E03131;stroke-width:16;stroke-linecap:round}
.sc-ok{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:820px;padding:12px 30px;border-radius:999px;background:#2B8A3E;color:#fff;font:800 32px "Bricolage Grotesque";letter-spacing:.06em}''',
    js='''tl.fromTo("#{id}c",{opacity:0,y:40,rotation:-3},{opacity:1,y:0,rotation:0,duration:.35,ease:"back.out(1.8)"},@debut);
tl.to("#{id}x",{attr:{"stroke-dashoffset":0},duration:.3,ease:"power3.in"},@aucun);
tl.to("#{id}c",{opacity:.55,scale:.95,duration:.3},@aucun+.25);
gsap.set("#{id}ok",{opacity:0});tl.fromTo("#{id}ok",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"},@abonnement);''',
    sons=[("error", "aucun"), ("pop", "abonnement")])

SHOTS = [
    dict(at="Vous codez avec", kind="term", title="Claude Code", titre_scene="En plein projet…",
         lines=[("cmd", "Créer la page d'accueil", None), ("ok", "✓ Lecture des fichiers du projet", "codez"), ("ok", "✓ Écriture de 12 composants", "plein")],
         progression=("Construction", 82, "projet")),
    dict(at="et là, bloqué", kind="term", title="Claude Code", titre_scene="En plein projet…", teinte="rouge",
         lines=[("cmd", "Créer la page d'accueil", None), ("err", "✗ Bloqué", "bloqué"), ("err", "✗ Limite atteinte", "atteinte")]),
    dict(at="Plus de crédits", kind="compteur", depart=25, valeur=0, suffixe=" %", label="crédits restants", at_word="crédits"),
    dict(at="Et pour continuer", kind="badge", titre_scene="Pour continuer…", etiquette="Plan Pro · Plan Max", texte="100 $", sous="par mois", at_word="100"),
    dict(at="Mais aujourd'hui", kind="strike2", old="100 $ par mois", new="rien du tout", strike_at="aujourd'hui", new_at="rien"),
    dict(at="Imaginez une réserve", kind="compteur", valeur=10, suffixe=" milliards", taille=170, label="de tokens gratuits chaque mois", at_word="milliards"),
    dict(at="branchée directement", kind="scene", **CABLE),
    dict(at="Plus de pause", kind="chips", items=[("plus de pause", "green", "pause"), ("plus de blocage", "green", "blocage"), ("sans limite", "gold", "limite")]),
    dict(at="Dans cette vidéo", kind="etapes", titre_scene="La méthode complète"),
    dict(at="pour faire tourner", kind="badge", etiquette="Faire tourner Claude Code", texte="100 %", sous="gratuit", at_word="100"),
    dict(at="sans aucun abonnement", kind="scene", **ABO),
    dict(at="Mais attention", kind="etapes", titre_scene="Attention !", cassee=2, cassee_at="sautez", alerte="ça ne marchera pas", alerte_at="marchera"),
    dict(at="Alors restez bien", kind="etapes", titre_scene="Restez jusqu'à la fin", coche=[("Alors", 0), ("restez", 1), ("bien", 2), ("fin", 3)]),
    dict(at="Allez, on passe", kind="term", title="Claude Code", titre_scene="On passe en direct !",
         lines=[("cmd", "claude", None), ("ok", "✓ Passerelle gratuite détectée", "passe"), ("ok", "✓ 10 milliards de tokens disponibles", "active")],
         progression=("Activation", 96, "direct")),
]
