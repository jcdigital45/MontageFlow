# MontageFlow : scènes « studio » (une idée à la fois, en très grand, en mouvement continu).
# - le texte s'écrit MOT PAR MOT exactement quand la voix le prononce, le mot-clé change de police / de couleur ;
# - de la vraie profondeur : cartes en arc 3D, capture posée sur une table, blocs 3D qui s'empilent, cubes d'étapes ;
# - des chiffres qui défilent comme un compteur à rouleaux (flou de mouvement) et se posent sur le mot.
# Palette de référence du kit (recolorée par theme.py) : encre #1F1E1D, accent #F2C200, gris #A3A199 / #73726C,
# cartes #FFFFFF, filets #E3DFD4. Polices : "Montserrat" = titre, "MFBody" = texte, "MFAccent" = mot-clé.
import html as H, math, unicodedata

TH = None          # thème, posé par build.py
CW, CH = 1920, 1080   # scène 16:9 (en reel, les scènes sont posées dans le cadre vertical, à l'échelle)
FW, FH = 1920, 1080   # taille réelle de l'image (posée par build.py) : 1080x1920 en reel
NATIF = False         # vrai pendant un plan texte posé directement dans l'image (phrase, chiffre, fin)
def _W(): return FW if NATIF else CW
def _H(): return FH if NATIF else CH

def _plain(x):
    x = "".join(c for c in unicodedata.normalize("NFD", x.lower()) if unicodedata.category(c) != "Mn")
    return "".join(c for c in x if c.isalnum())

# ---------- icônes (tracés simples dessinés pour MontageFlow, trait 2 px, grille 24)
ICO = {
    "recherche": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4.2-4.2"/>',
    "micro": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M8 21h8"/>',
    "idee": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/>',
    "onde": '<path d="M3 12h1.5M6.5 9v6M10 5v14M13.5 8v8M17 10v4M20.5 11.5v1"/>',
    "cube": '<path d="M12 2.5l8.5 4.75v9.5L12 21.5l-8.5-4.75v-9.5z"/><path d="M3.5 7.25L12 12l8.5-4.75M12 12v9.5"/>',
    "image": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-10 9"/>',
    "script": '<path d="M5 6h14M5 10h14M5 14h9M5 18h6"/>',
    "video": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9.2l5 2.8-5 2.8z"/>',
    "horloge": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
    "calendrier": '<rect x="3" y="5" width="18" height="16" rx="2.5"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "robot": '<rect x="5" y="8" width="14" height="11" rx="3.5"/><path d="M12 4.5V8M9.5 13v.5M14.5 13v.5M9.5 16.5h5"/><circle cx="12" cy="3.5" r="1"/>',
    "montage": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18M8 4v5M13 4v5M18 4v5M10 13l4 2.5-4 2.5z"/>',
    "carte": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
    "musique": '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
    "telephone": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    "personnage": '<circle cx="12" cy="7.5" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "livre": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5V5.5M20 18v3H6.5"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "croix": '<path d="M6 6l12 12M18 6L6 18"/>',
    "fusee": '<path d="M12 3c3.5 2 5 5.5 5 9l-2.5 3h-5L7 12c0-3.5 1.5-7 5-9z"/><circle cx="12" cy="9.5" r="1.6"/><path d="M9.5 15L8 20l4-2.5 4 2.5-1.5-5"/>',
    "eclair": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "cadenas": '<rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11"/>',
    "etoile": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "argent": '<circle cx="12" cy="12" r="9"/><path d="M15 8.5c-.6-1-1.7-1.5-3-1.5-1.8 0-3 1-3 2.4 0 3.2 6 1.8 6 5 0 1.4-1.3 2.6-3 2.6-1.4 0-2.6-.6-3.2-1.7M12 5.5v2M12 17v1.5"/>',
    "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5"/>',
    "terminal": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M7 9.5l3 2.5-3 2.5M12.5 15H17"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
    "coeur": '<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.3 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/>',
    "cadeau": '<rect x="3.5" y="9" width="17" height="11.5" rx="2"/><path d="M3 9h18M12 9v11.5M12 9c-1.5-3-5.5-4-5.5-1.5S10 9 12 9zm0 0c1.5-3 5.5-4 5.5-1.5S14 9 12 9z"/>',
    "lecture": '<path d="M7 4.5v15l12-7.5z"/>',
}
def ico(name, size=64, sw=2.0, col="currentColor"):
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="{col}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICO.get(name, ICO["etoile"])}</svg>')

# couleurs fixes des blocs / cubes (pas recolorées par le thème) ; "accent" = couleur d'accent du style
BLOC = {"turquoise": "#2BB3B1", "jaune": "#F5B32E", "orange": "#F07A2B", "bleu": "#3F72D9", "rouge": "#E0493E",
        "violet": "#7C5CE0", "vert": "#2FA866", "rose": "#E8508C"}
def _bc(c):
    if c == "accent": return "#%02X%02X%02X" % TH.ac
    return BLOC.get(c, c if str(c).startswith("#") else BLOC["turquoise"])
def _shade(hx, k):
    r, g, b = (int(hx[i:i + 2], 16) for i in (1, 3, 5))
    m = (255, 255, 255) if k > 0 else (0, 0, 0); k = abs(k)
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * k) for x, y in zip((r, g, b), m))

# ---------- le coeur du style : un texte qui s'écrit au rythme de la voix
def _timed_tokens(texte, words, t, e):
    """découpe `texte` en mots ("/" = retour à la ligne, *mot* = mot-clé, ~mot~ = mot barré) et donne à chacun
    l'instant où la voix le prononce (mot reconnu dans la phrase du plan), sinon juste après le précédent."""
    toks, ptr, last = [], 0, None
    for line_i, line in enumerate(texte.split("/")):
        for raw in line.split():
            kw = raw.startswith("*") and raw.rstrip(".,!?:;…").endswith("*")
            st = raw.startswith("~") and raw.rstrip(".,!?:;…").endswith("~")
            w = raw.replace("*", "").replace("~", "")
            p, at = _plain(w), None
            if p:
                for j in range(ptr, min(len(words), ptr + 6)):
                    if _plain(words[j]["w"]) == p:
                        at, ptr = words[j]["s"], j + 1; break
            if at is None: at = (last + .12) if last is not None else t + .05
            at = max(t, min(at, e - .1)); last = at
            toks.append(dict(w=w, at=at, kw=kw, st=st, br=False))
        if toks and line_i < texte.count("/"): toks[-1]["br"] = True
    return toks

def texte_bloc(I, P, fx, name, texte, words, t, e, taille=120, place="centre", cles=(), barres=(), icones=None,
               poids=800, gris=True, largeur=None, son=False, encre="#1F1E1D"):
    """bloc de texte animé mot à mot ; renvoie (html, js, liste des instants)"""
    toks = _timed_tokens(texte, words, t, e)
    cles = {_plain(c) for c in cles}; barres = {_plain(b) for b in barres}; icones = {_plain(k): v for k, v in (icones or {}).items()}
    sty = TH.mot_cle if TH else "couleur"
    al = {"centre": "center", "gauche": "left", "droite": "right"}.get(place, "center")
    html, js = [], []
    for q, tk in enumerate(toks):
        p = _plain(tk["w"]); kw = tk["kw"] or p in cles; st = tk["st"] or p in barres
        wid = I(f"{name}w{q}")
        cls = "stw" + (" mfk mfk-" + sty if kw else "") + (" sts" if st else "")
        ic = f'<span class="stic">{ico(icones[p], round(taille * .78), 2.2)}</span>' if p in icones else ""
        strike = f'<i class="stbar" id="{wid}b"></i>' if st else ""
        hl = f'<i class="sthl" id="{wid}h"></i>' if kw and sty == "surligne" else ""
        html.append(f'<span class="{cls}" id="{wid}">{hl}{ic}{H.escape(tk["w"])}{strike}</span>' + ("<br>" if tk["br"] else " "))
        a = tk["at"] - .04
        js.append(f'tl.fromTo("#{wid}",{{opacity:0,y:{round(taille * .32)},filter:"blur(8px)"}},'
                  f'{{opacity:1,y:0,filter:"blur(0px)",duration:.32,ease:"power3.out"}},{P(a)});')
        if gris and not kw:   # le mot arrive gris clair puis se pose à l'encre : l'oeil suit la voix
            js.append(f'gsap.set("#{wid}",{{color:"#A3A199"}});tl.to("#{wid}",{{color:"{encre}",duration:.3,ease:"power1.out"}},{P(a + .16)});')
        if kw:
            js.append(f'tl.fromTo("#{wid}",{{scale:.86}},{{scale:1,duration:.45,ease:"back.out(2.2)"}},{P(a)});')
            if hl: js.append(f'gsap.set("#{wid}h",{{scaleX:0}});tl.to("#{wid}h",{{scaleX:1,duration:.35,ease:"power3.out"}},{P(a + .15)});')
            if son: fx(tk["at"], "pop")
        if st:
            js.append(f'gsap.set("#{wid}b",{{scaleX:0}});tl.to("#{wid}b",{{scaleX:1,duration:.3,ease:"power2.inOut"}},{P(a + .35)});'
                      f'tl.to("#{wid}",{{color:"#A3A199",duration:.3}},{P(a + .45)});')
    largeur = largeur or _W() - 260
    longest = max((len(tk["w"]) for tk in toks), default=1)   # un mot ne doit jamais déborder de l'écran
    taille = min(taille, round((_W() - 200) / (longest * .62)))
    st_ = (f'font-size:{taille}px;font-weight:{poids};text-align:{al};max-width:{largeur}px')
    return f'<div class="stx" style="{st_}">{"".join(html)}</div>', js, [tk["at"] for tk in toks]

def _taille_auto(texte):
    n = len(texte.replace("*", "").replace("~", "").replace("/", ""))
    k = 1.0 if _W() >= _H() else .72   # en reel (9:16) l'écran est plus étroit
    return round(k * (170 if n <= 12 else 140 if n <= 22 else 112 if n <= 38 else 92 if n <= 60 else 76))

def _words(s):
    return s.get("w", [])

def _txt_default(s):
    return " ".join(w["w"].strip() for w in _words(s))

# ---------- types de plans
def k_phrase(s, t, e, d, I, W, P, R, fx, t0):
    # la phrase s'écrit mot à mot avec la voix. texte="Et ses *revenus*" (sinon : les mots prononcés pendant le plan)
    # cle=["revenus"], barre=["Blender"], icones={"IA": "robot"}, taille=140, place="centre"|"gauche"|"haut",
    # sous="pas un chiffre officiel" (2e ligne, plus petite), sous_at="officiel", etiquette="Estimation Social Blade"
    texte = s.get("texte") or _txt_default(s); sz = s.get("taille") or _taille_auto(texte)
    place = s.get("place", "centre")
    h1, js, ats = texte_bloc(I, P, fx, "p", texte, _words(s), t, e, sz, "gauche" if place == "gauche" else "centre",
                             s.get("cle", ()), s.get("barre", ()), s.get("icones"), son=s.get("son", True))
    sous = ""
    if s.get("sous"):
        h2, j2, _ = texte_bloc(I, P, fx, "q", s["sous"], _words(s), max(W(s.get("sous_at"), ats[-1] + .2), t), e,
                               round(sz * .45), "gauche" if place == "gauche" else "centre", s.get("cle", ()), gris=True, poids=700)
        sous = f'<div class="stsous">{h2}</div>'; js += j2
    chip = ""
    if s.get("etiquette"):
        chip = f'<div class="stchip" id="{I("ch")}">{H.escape(s["etiquette"])}</div>'
        js.append(f'tl.fromTo("#{I("ch")}",{{opacity:0,y:-14}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{P(t)});')
    pos = {"gauche": "align-items:flex-start;padding-left:150px", "haut": "justify-content:flex-start;padding-top:170px"}.get(place, "")
    return f'<div class="stwrap" style="{pos}">{chip}{h1}{sous}</div>', js

def roule_bloc(I, P, fx, name, parties, t, taille=220, couleur="encre"):
    """chiffre à rouleaux : parties=[("12 000 $", instant), ("– 197 000 $", instant2)] ; chaque partie défile puis se pose."""
    html, js = [], []
    taille = min(taille, round((_W() - 160) / (max(1, sum(len(x) for x, _ in parties)) * .6)))   # ne déborde jamais
    col = {"accent": "#F2C200", "encre": "#1F1E1D"}.get(couleur, couleur)
    for pi, (txt, at) in enumerate(parties):
        pid = I(f"{name}p{pi}"); spans = []
        dur = max(.6, min(2.6, at - t - .05)) if pi == 0 else .8; start = at - dur   # le 1er chiffre roule dès l'ouverture du plan
        nd = sum(c.isdigit() for c in txt); di = 0
        for ci, c in enumerate(txt):
            if c.isdigit():
                n = 8 + 3 * (nd - di); di += 1; tgt = int(c)
                seq = [(tgt - n + j) % 10 for j in range(n + 1)]
                cid = f"{pid}c{ci}"
                spans.append(f'<span class="rlc"><i class="rlz">{c}</i><span class="rls" id="{cid}">{"".join(f"<b>{x}</b>" for x in seq)}</span></span>')
                js.append(f'tl.fromTo("#{cid}",{{y:0,filter:"blur(5px)"}},{{y:"-{n}em",filter:"blur(0px)",duration:{dur:.2f},ease:"power4.out"}},{P(start)});')
            else:
                spans.append(f'<span class="rlx">{"&nbsp;" if c == " " else H.escape(c)}</span>')
        wid = round(len(txt) * .6 * taille)
        sty = f'color:{col}' + (f';max-width:0;margin-left:.22em' if pi else '')
        html.append(f'<span class="rlp" id="{pid}" style="{sty}">{"".join(spans)}</span>')
        if pi:
            js.append(f'tl.to("#{pid}",{{maxWidth:{wid},duration:.45,ease:"power3.out"}},{P(start - .1)});')
        else:
            js.append(f'tl.fromTo("#{pid}",{{opacity:0,scale:.92}},{{opacity:1,scale:1,duration:.35,ease:"power3.out"}},{P(start)});')
        js.append(f'tl.fromTo("#{pid}",{{scale:1}},{{scale:1.05,duration:.12,yoyo:true,repeat:1,ease:"power2.out"}},{P(at)});')
        fx(at, "ding")
    return f'<div class="zrl" style="font-size:{taille}px">{"".join(html)}</div>', js

def _parties(s, W, t):
    if s.get("parties"):
        return [(txt, max(W(cue, t + 1.0 + i * .8), t + .7)) for i, (txt, cue) in enumerate(s["parties"])]
    return [(s["valeur"], max(W(s.get("at_word"), t + 1.0), t + .7))]

def k_chiffre(s, t, e, d, I, W, P, R, fx, t0):
    # gros chiffre à rouleaux : valeur="1 171 333 358", at_word="milliard" ; ou parties=[("12 000 $","12000"),("– 197 000 $","197")]
    # couleur="accent"|"encre", taille=220, etiquette="Estimation Social Blade", sous="par mois", sous_at="mois", place="centre"|"haut"
    parts = _parties(s, W, t)
    h1, js = roule_bloc(I, P, fx, "r", parts, t, s.get("taille", 220), s.get("couleur", "accent"))
    extra = ""
    if s.get("sous"):
        h2, j2, _ = texte_bloc(I, P, fx, "q", s["sous"], _words(s), max(W(s.get("sous_at"), parts[-1][1] + .25), t), e, s.get("taille_sous", 64), poids=700)
        extra = f'<div class="stsous">{h2}</div>'; js += j2
    chip = ""
    if s.get("etiquette"):
        chip = f'<div class="stchip" id="{I("ch")}">{H.escape(s["etiquette"])}</div>'
        js.append(f'tl.fromTo("#{I("ch")}",{{opacity:0,y:-14}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{P(t)});')
    pos = "justify-content:flex-start;padding-top:150px" if s.get("place") == "haut" else ""
    return f'<div class="stwrap" style="{pos}">{chip}{h1}{extra}</div>', js

def _titre(s, I, P, fx, W, t, e, key="titre", name="t", taille=None, encre="#1F1E1D"):
    """titre optionnel au-dessus d'une scène : texte (mot à mot) ou chiffre à rouleaux (titre_chiffre / titre_parties)"""
    if s.get(key + "_parties") or s.get(key + "_chiffre"):
        parts = ([(x, max(W(c, t + .9 + i * .8), t + .6)) for i, (x, c) in enumerate(s[key + "_parties"])] if s.get(key + "_parties")
                 else [(s[key + "_chiffre"], max(W(s.get(key + "_at"), t + .9), t + .6))])
        return roule_bloc(I, P, fx, name, parts, t, taille or 150, s.get("couleur", "accent"))
    if not s.get(key): return "", []
    tx = s[key]; tz = taille or s.get(key + "_taille") or min(110, _taille_auto(tx))
    h, j, _ = texte_bloc(I, P, fx, name, tx, _words(s), max(W(s.get(key + "_at"), t), t), e, tz, cles=s.get("cle", ()), barres=s.get("barre", ()), encre=encre)
    return h, j

def k_capture3d(s, t, e, d, I, W, P, R, fx, t0):
    # vraie capture d'écran mise en scène en 3D : image="socialblade.png", incline="table"|"gauche"|"droite"|"face"
    # titre="Et ses *revenus*" ou titre_parties=[("12 000 $","12000"),("– 197 000 $","197")], etiquette="Estimation Social Blade"
    # cadres=[(x%, y%, l%, h%, "mot")] : encadré rouge dessiné sur l'image au mot ; sous="par mois", sous_at="mois"
    inc = s.get("incline", "table")
    rot = {"table": "rotateX(52deg)", "gauche": "rotateY(24deg) rotateX(6deg)", "droite": "rotateY(-24deg) rotateX(6deg)", "face": "rotateX(0deg)"}[inc]
    rot0 = {"table": "rotateX(70deg)", "gauche": "rotateY(40deg)", "droite": "rotateY(-40deg)", "face": "rotateX(10deg)"}[inc]
    box = {"table": "left:210px;top:560px;width:1500px", "gauche": "left:880px;top:200px;width:1100px",
           "droite": "left:-60px;top:200px;width:1100px", "face": "left:360px;top:250px;width:1200px"}[inc]
    cad = ""
    js = []
    for q, (x, y, w, hh, cue) in enumerate(s.get("cadres", [])):
        cid = I(f"k{q}"); at = max(W(cue, t + .8), t + .3)
        cad += f'<div class="c3k" id="{cid}" style="left:{x}%;top:{y}%;width:{w}%;height:{hh}%"></div>'
        js.append(f'gsap.set("#{cid}",{{opacity:0}});tl.fromTo("#{cid}",{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{P(at)});')
        fx(at, "pop")
    h = (f'<div class="c3st"><div class="c3" id="{I("c")}" style="{box};transform:{rot}">'
         f'<img src="assets/{s["image"]}" alt="" />{cad}</div></div>')
    js.insert(0, f'tl.fromTo("#{I("c")}",{{opacity:0,y:160,transform:"{rot0}"}},{{opacity:1,y:0,transform:"{rot}",duration:.8,ease:"expo.out"}},{P(t)});')
    js.append(f'tl.to("#{I("c")}",{{y:-30,duration:{max(d, .5):.2f},ease:"none"}},{P(t + .8)});')
    th, tj = _titre(s, I, P, fx, W, t, e)
    js += tj
    tpos = {"table": "justify-content:flex-start;padding-top:190px", "gauche": "align-items:flex-start;padding-left:120px;padding-right:1000px",
            "droite": "align-items:flex-end;padding-right:120px;padding-left:1000px", "face": "justify-content:flex-start;padding-top:70px"}[inc]
    sous = ""
    if s.get("sous"):
        h2, j2, _ = texte_bloc(I, P, fx, "q", s["sous"], _words(s), max(W(s.get("sous_at"), t + 1.5), t), e, 56, poids=700)
        sous = f'<div class="stsous" style="margin-top:6px">{h2}</div>'; js += j2
    chip = ""
    if s.get("etiquette"):
        chip = f'<div class="stchip" id="{I("ch")}">{H.escape(s["etiquette"])}</div>'
        js.append(f'tl.fromTo("#{I("ch")}",{{opacity:0,y:-14}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{P(t)});')
    return h + f'<div class="stwrap" style="{tpos}">{chip}{th}{sous}</div>', js

def k_arc(s, t, e, d, I, W, P, R, fx, t0):
    # cartes (miniatures, captures, vidéos) en arc de cercle 3D qui tourne lentement :
    # images=[("mini1.jpg", "36 M de vues"), "mini2.jpg", ...], format="portrait"|"paysage", disposition="arc"|"mur"
    # titre="style *Roblox*" (en bas) ou titre_chiffre="1 171 333 358" + titre_at="vues" (en haut), sombre=True (voile sur les cartes)
    imgs = [x if isinstance(x, (list, tuple)) else (x, "") for x in s["images"]]
    n = len(imgs); por = s.get("format", "portrait") == "portrait"
    cw, ch = (340, 480) if por else (560, 340)
    js = []
    if s.get("disposition", "arc") == "mur":
        cols = max(4, math.ceil(math.sqrt(n * 2.2))); rows = math.ceil(max(n, cols * 3) / cols)
        cells = ""
        for q in range(cols * rows):
            src, _ = imgs[q % n]
            cells += f'<div class="mwc" style="width:{cw}px;height:{ch}px"><img src="assets/{src}" alt="" /></div>'
        h = (f'<div class="mw3"><div class="mw" id="{I("m")}" style="grid-template-columns:repeat({cols},{cw}px)">{cells}</div></div>'
             f'<div class="mwv"></div>')
        js.append(f'tl.fromTo("#{I("m")}",{{x:120,opacity:0}},{{x:-160,opacity:1,duration:{max(d, .5):.2f},ease:"none"}},{P(t)});')
        js.append(f'tl.to("#{I("m")}",{{opacity:1,duration:.01}},{P(t + .5)});')
    else:
        step = s.get("ecart", 11 if por else 14); Rr = s.get("rayon", 1500)
        cards = ""
        for q, (src, lab) in enumerate(imgs):
            th = (q - (n - 1) / 2) * step
            lb = f'<div class="acl">{H.escape(lab)}</div>' if lab else ""
            cards += (f'<div class="acc" style="width:{cw}px;height:{ch}px;margin:{-ch / 2:.0f}px 0 0 {-cw / 2:.0f}px;'
                      f'transform:rotateY({th:.1f}deg) translateZ({-Rr}px)"><div class="aci" id="{I(f"a{q}")}"><img src="assets/{src}" alt="" />{lb}</div></div>')
            js.append(f'tl.fromTo("#{I(f"a{q}")}",{{opacity:0,y:120,scale:.85}},{{opacity:1,y:0,scale:1,duration:.6,ease:"expo.out"}},{P(t + .05 + abs(q - (n - 1) / 2) * .06)});')
        h = (f'<div class="ac3"><div class="acr" id="{I("r")}" style="transform:translateZ({Rr - s.get("recul", 150)}px)">{cards}</div></div>')
        js.append(f'tl.fromTo("#{I("r")}",{{rotationY:{-step * .6:.1f}}},{{rotationY:{step * .6:.1f},duration:{max(d, .5) + .3:.2f},ease:"none"}},{P(t)});')
    if s.get("sombre"): h += '<div class="mwv"></div>'
    sur_image = s.get("disposition") == "mur" or s.get("sombre")
    th, tj = _titre(s, I, P, fx, W, t, e, taille=s.get("titre_taille"), encre="#FEFEFE" if sur_image else "#1F1E1D")
    js += tj
    haut = bool(s.get("titre_chiffre") or s.get("titre_parties")) or s.get("titre_place") == "haut"
    tpos = "justify-content:flex-start;padding-top:40px" if haut else ("justify-content:center" if s.get("titre_place") == "centre" else "justify-content:flex-end;padding-bottom:40px")
    return h + (f'<div class="stwrap{" stlight" if sur_image else ""}" style="{tpos}">{th}</div>' if th else ""), js

def _bloc3d(label, icon, col, w, hh=98, dz=28):
    top, side = _shade(col, .28), _shade(col, -.25)
    return (f'<div class="zb3" style="width:{w}px;height:{hh}px">'
            f'<i class="b3t" style="width:{w}px;height:{dz}px;top:{-dz}px;left:{dz / 2:.0f}px;background:{top}"></i>'
            f'<i class="b3s" style="width:{dz}px;height:{hh}px;left:{w}px;top:{-dz / 2:.0f}px;background:{side}"></i>'
            f'<div class="b3f" style="background:{col}">{ico(icon, 34, 2.4) if icon else ""}<span>{H.escape(label)}</span></div></div>')

def _horloge(I, P, t, d, cx, cy, r=170):
    """horloge dont les aiguilles tournent très vite (avec traînée) : le temps qui file"""
    ticks = "".join(f'<line x1="{100 + 82 * math.sin(a)}" y1="{100 - 82 * math.cos(a)}" x2="{100 + (72 if k % 3 == 0 else 77) * math.sin(a)}" '
                    f'y2="{100 - (72 if k % 3 == 0 else 77) * math.cos(a)}" class="hkt"/>'
                    for k, a in ((k, k * math.pi / 6) for k in range(12)))
    trails = "".join(f'<g id="{I(f"hm{q}")}" style="transform-origin:100px 100px;opacity:{.5 - q * .07:.2f}"><line x1="100" y1="100" x2="100" y2="34" class="hkm"/></g>' for q in range(1, 7))
    h = (f'<svg class="hk" id="{I("hk")}" viewBox="0 0 200 200" style="left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px">'
         f'<circle cx="100" cy="100" r="92" class="hkf"/>{ticks}{trails}'
         f'<g id="{I("hm0")}" style="transform-origin:100px 100px"><line x1="100" y1="100" x2="100" y2="30" class="hkm"/></g>'
         f'<g id="{I("hh")}" style="transform-origin:100px 100px"><line x1="100" y1="100" x2="100" y2="52" class="hkh"/></g>'
         f'<circle cx="100" cy="100" r="5" class="hkc"/></svg>')
    turns = max(2, round(d * 1.2))
    js = [f'tl.fromTo("#{I("hk")}",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.45,ease:"back.out(1.7)"}},{P(t)});']
    for q in range(7):
        js.append(f'tl.fromTo("#{I(f"hm{q}")}",{{rotation:{-q * 9},svgOrigin:"100 100"}},{{rotation:{360 * turns - q * 9},svgOrigin:"100 100",duration:{max(d, .5):.2f},ease:"power1.inOut"}},{P(t + .1)});')
    js.append(f'tl.fromTo("#{I("hh")}",{{rotation:120,svgOrigin:"100 100"}},{{rotation:{120 + 30 * turns},svgOrigin:"100 100",duration:{max(d, .5):.2f},ease:"power1.inOut"}},{P(t + .1)});')
    return h, js

def k_horloge(s, t, e, d, I, W, P, R, fx, t0):
    # horloge aux aiguilles qui s'emballent : titre="LE PROBLÈME" (haut), mot="LE *TEMPS*", mot_at="temps" (bas)
    h, js = _horloge(I, P, t, d, 960, 520, 230)
    th, tj = _titre(s, I, P, fx, W, t, e, taille=s.get("titre_taille", 64)); js += tj
    out = h + (f'<div class="stwrap" style="justify-content:flex-start;padding-top:60px">{th}</div>' if th else "")
    if s.get("mot"):
        mh, mj, _ = texte_bloc(I, P, fx, "m", s["mot"], _words(s), max(W(s.get("mot_at"), t + .8), t), e, 120, cles=s.get("cle", ()), gris=False, poids=900)
        out += f'<div class="stwrap" style="justify-content:flex-end;padding-bottom:70px">{mh}</div>'; js += mj
    fx(t + .1, "whoosh")
    return out, js

def k_blocs(s, t, e, d, I, W, P, R, fx, t0):
    # blocs 3D qui tombent et s'empilent, un par mot : items=[("Trouver le sujet","recherche","turquoise","sujet"), ...]
    # horloge=True (horloge à droite), titre="Le travail"
    items = s["items"]; n = len(items); clock = s.get("horloge", False)
    bw = 680; left = 240 if clock else (CW - bw) / 2; base = 880
    h, js = "", []
    for q, it in enumerate(items):
        lab, ic, col, cue = (list(it) + [None] * 4)[:4]
        col = _bc(col or list(BLOC)[q % len(BLOC)])
        at = max(W(cue, t + .3 + q * .5), t + .1)
        jx = (-1) ** q * (14 + 6 * (q % 3)); rz = (-1) ** (q + 1) * (1.2 + .4 * (q % 2))
        y = base - (q + 1) * 112
        bid = I(f"b{q}")
        h += f'<div class="b3w" id="{bid}" style="left:{left + jx:.0f}px;top:{y}px">{_bloc3d(lab, ic, col, bw)}</div>'
        js.append(f'gsap.set("#{bid}",{{opacity:0}});tl.fromTo("#{bid}",{{opacity:0,y:-520,rotation:{rz * 4:.1f}}},'
                  f'{{opacity:1,y:0,rotation:{rz:.1f},duration:.55,ease:"bounce.out"}},{P(at - .25)});')
        fx(at, "hit" if q else "pop")
    if clock:
        hh, hj = _horloge(I, P, t, d, 1480, 450, 200); h += hh; js += hj
    th, tj = _titre(s, I, P, fx, W, t, e, taille=72); js += tj
    if th: h += f'<div class="stwrap" style="justify-content:flex-start;padding-top:60px">{th}</div>'
    return h, js

def k_cartes(s, t, e, d, I, W, P, R, fx, t0):
    # cartes à icône qui arrivent une à une : items=[("idee","Une *idée*","idée"), ("onde","Une *voix off*","voix"),
    #   ("cube","Un *skill*","skill", "Gratuit")]  -> 4e valeur = carte mise en avant (couleur accent + badge)
    items = s["items"]; n = len(items); cw, chh, gap = 300, 330, 56
    x0 = (CW - n * cw - (n - 1) * gap) / 2; h, js = "", []
    for q, it in enumerate(items):
        ic, lab, cue, badge = (list(it) + [None] * 4)[:4]
        at = max(W(cue, t + .3 + q * .6), t + .1); cid = I(f"c{q}")
        lab_h = "".join(f'<span class="{"mfk mfk-" + TH.mot_cle if w.startswith("*") else ""}">{H.escape(w.strip("*"))}</span> ' for w in lab.split())
        hi = " hi" if badge else ""
        bd = f'<div class="ckb">{H.escape(badge)}</div>' if badge else ""
        h += (f'<div class="zck{hi}" id="{cid}" style="left:{x0 + q * (cw + gap):.0f}px;top:{(CH - chh) / 2 + 40:.0f}px;width:{cw}px;height:{chh}px">'
              f'{bd}<div class="cki">{ico(ic, 130, 1.6)}</div><div class="ckl">{lab_h}</div></div>')
        if s.get("fantomes", True):   # la carte est déjà là, en filigrane, avant d'être dite
            js.append(f'tl.fromTo("#{cid}",{{opacity:0,y:30}},{{opacity:.14,y:0,duration:.4,ease:"power2.out"}},{P(t + .05 + q * .08)});'
                      f'tl.fromTo("#{cid}",{{opacity:.14,scale:.92}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2)"}},{P(at - .12)});')
        else:
            js.append(f'gsap.set("#{cid}",{{opacity:0}});tl.fromTo("#{cid}",{{opacity:0,y:90,rotation:{(-1) ** q * 5},scale:.9}},'
                      f'{{opacity:1,y:0,rotation:0,scale:1,duration:.5,ease:"back.out(1.6)"}},{P(at - .12)});')
        if badge: js.append(f'tl.fromTo("#{cid} .ckb",{{scale:0,rotation:-25}},{{scale:1,rotation:-6,duration:.4,ease:"back.out(3)"}},{P(at + .25)});')
        fx(at, "pop")
    th, tj = _titre(s, I, P, fx, W, t, e, taille=84); js += tj
    if th: h += f'<div class="stwrap" style="justify-content:flex-start;padding-top:90px">{th}</div>'
    return h, js

def k_cubes(s, t, e, d, I, W, P, R, fx, t0):
    # étapes en cubes 3D numérotés reliés par un trait : items=[("recherche","Un *sujet*","sujet","turquoise"), ...], titre="*3* étapes, c'est tout"
    items = s["items"]; n = len(items); sz = 200; gap = 260; fant = s.get("fantomes", True)
    x0 = (CW - n * sz - (n - 1) * gap) / 2; y0 = 400; h, js = "", []
    h += (f'<svg class="cbl" viewBox="0 0 {CW} {CH}"><line id="{I("ln")}" x1="{x0 + sz / 2}" y1="{y0 + sz / 2}" x2="{x0 + (n - 1) * (sz + gap) + sz / 2}" '
          f'y2="{y0 + sz / 2}" pathLength="1000" stroke-dasharray="1000" stroke-dashoffset="1000"/></svg>')
    first = None
    for q, it in enumerate(items):
        ic, lab, cue, col = (list(it) + [None] * 4)[:4]
        col = _bc(col or ["turquoise", "orange", "jaune", "bleu", "violet"][q % 5])
        at = max(W(cue, t + .4 + q * .7), t + .1); first = first or at; cid = I(f"u{q}")
        lab_h = "".join(f'<span class="{"mfk mfk-" + TH.mot_cle if w.startswith("*") else ""}">{H.escape(w.strip("*"))}</span> ' for w in lab.split())
        dz = 34
        h += (f'<div class="cu" id="{cid}" style="left:{x0 + q * (sz + gap):.0f}px;top:{y0}px;width:{sz}px;height:{sz}px">'
              f'<i class="b3t" style="width:{sz}px;height:{dz}px;top:{-dz}px;left:{dz / 2:.0f}px;background:{_shade(col, .3)}"></i>'
              f'<i class="b3s" style="width:{dz}px;height:{sz}px;left:{sz}px;top:{-dz / 2:.0f}px;background:{_shade(col, -.28)}"></i>'
              f'<div class="cuf" style="background:{col}">{ico(ic, 104, 2.2)}</div>'
              f'<div class="cun">{q + 1}</div><div class="cul">{lab_h}</div></div>')
        js.append(f'tl.fromTo("#{cid}",{{opacity:0,y:30}},{{opacity:.16,y:0,duration:.4,ease:"power2.out"}},{P(t + .05 + q * .08)});'
                  f'tl.fromTo("#{cid}",{{opacity:.16,y:0,scale:.9}},{{opacity:1,y:-14,scale:1,duration:.45,ease:"back.out(2)"}},{P(at - .12)});'
                  f'tl.to("#{cid}",{{y:0,duration:.3,ease:"power2.in"}},{P(at + .33)});')
        fx(at, "pop")
    js.append(f'tl.to("#{I("ln")}",{{attr:{{"stroke-dashoffset":0}},duration:{max(.6, min(2.5, e - first - .3)):.2f},ease:"power1.inOut"}},{P(first)});')
    th, tj = _titre(s, I, P, fx, W, t, e, taille=84); js += tj
    if th: h += f'<div class="stwrap" style="justify-content:flex-start;padding-top:110px">{th}</div>'
    return h, js

def k_calendrier(s, t, e, d, I, W, P, R, fx, t0):
    # semaine qui se coche jour après jour : titre="Chaque jour. *Toute seule.*", jours=["Lun",...], numeros=[8,...,14], fin_at="seule"
    jours = s.get("jours", ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]); nums = s.get("numeros")
    n = len(jours); bw, gap = 132, 26; x0 = (CW - n * bw - (n - 1) * gap) / 2
    a0 = t + .5; a1 = max(W(s.get("fin_at"), e - .4), a0 + .6)
    h, js = "", []
    for q, j in enumerate(jours):
        at = a0 + (a1 - a0) * q / max(1, n - 1); cid = I(f"d{q}")
        num = f'<div class="cln">{nums[q]}</div>' if nums else ""
        h += (f'<div class="cl" style="left:{x0 + q * (bw + gap):.0f}px"><div class="cld">{H.escape(j)}</div>'
              f'<div class="clb" id="{cid}"><span>{ico("check", 70, 3)}</span></div>{num}</div>')
        js.append(f'tl.fromTo("#{cid}",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"back.out(2)"}},{P(t + .05 + q * .05)});')
        js.append(f'tl.to("#{cid}",{{className:"clb on",duration:.01}},{P(at)});'
                  f'tl.fromTo("#{cid} span",{{scale:0,rotation:-30}},{{scale:1,rotation:0,duration:.35,ease:"back.out(3)"}},{P(at)});')
        fx(at, "click")
    th, tj = _titre(s, I, P, fx, W, t, e, taille=78); js += tj
    if th: h += f'<div class="stwrap" style="justify-content:flex-start;padding-top:200px">{th}</div>'
    return h, js

def k_comparatif(s, t, e, d, I, W, P, R, fx, t0):
    # deux cartes face à face : gauche=("Cette chaîne","871,14 $","revenus sur 28 jours","video","chaîne"),
    # droite=("DocumentaireFlow","Nouvel outil","décembre 2026","idee","outil"), signe="croix"|"fleche"|"vs", signe_at="mot", titre="..."
    h, js = "", []
    for side, x in (("gauche", 290), ("droite", 1090)):
        tit, val, sous, ic, cue = (list(s[side]) + [None] * 5)[:5]
        at = max(W(cue, t + (.2 if side == "gauche" else .9)), t + .1); cid = I(side[0])
        h += (f'<div class="zcmp" id="{cid}" style="left:{x}px"><div class="cmph">{ico(ic or "etoile", 40, 2.2)}<span>{H.escape(tit)}</span></div>'
              f'<div class="cmpv">{H.escape(val)}</div><div class="cmps">{H.escape(sous or "")}</div></div>')
        js.append(f'gsap.set("#{cid}",{{opacity:0}});tl.fromTo("#{cid}",{{opacity:0,y:50,rotationY:{-25 if side == "gauche" else 25}}},'
                  f'{{opacity:1,y:0,rotationY:0,duration:.5,ease:"expo.out"}},{P(at)});')
        fx(at, "whoosh")
    sg = s.get("signe", "croix"); at = max(W(s.get("signe_at"), t + 1.4), t + .2)
    sym = {"croix": ico("croix", 70, 3), "fleche": '<svg viewBox="0 0 24 24" width="80" height="80" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg>',
           "vs": "<b>VS</b>"}[sg]
    h += f'<div class="cmpx {sg}" id="{I("x")}">{sym}</div>'
    js.append(f'gsap.set("#{I("x")}",{{opacity:0}});tl.fromTo("#{I("x")}",{{opacity:0,scale:0,rotation:-90}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.5)"}},{P(at)});')
    fx(at, "error" if sg == "croix" else "pop")
    th, tj = _titre(s, I, P, fx, W, t, e, taille=84); js += tj
    if th: h += f'<div class="stwrap" style="justify-content:flex-start;padding-top:150px">{th}</div>'
    return h, js

def k_fin(s, t, e, d, I, W, P, R, fx, t0):
    # signature de fin : texte="On *commence*", sous="tout de suite", marque="JC DIGITAL", images=[...] (le décor de la vidéo revient autour)
    h, js = "", []
    imgs = s.get("images", [])
    spots = [(-.03, .06, -8), (.81, .04, 7), (-.02, .72, 6), (.83, .7, -6), (.29, -.11, 4), (.57, .83, -4), (.12, .39, -10), (.74, .37, 9)]
    for q, src in enumerate(imgs[:8]):
        x, y, r = spots[q]; x, y = round(x * _W()), round(y * _H()); cid = I(f"i{q}")
        h += f'<div class="fni" id="{cid}" style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><img src="assets/{src}" alt="" /></div>'
        dx, dy = (x - _W() * .46) * .08, (y - _H() * .44) * .08
        js.append(f'tl.fromTo("#{cid}",{{opacity:0,scale:.6,x:{-dx * 3:.0f},y:{-dy * 3:.0f}}},{{opacity:1,scale:1,x:0,y:0,duration:.8,ease:"expo.out"}},{P(t + q * .05)});')
        js.append(f'tl.to("#{cid}",{{x:{dx:.0f},y:{dy:.0f},duration:{max(d, 1):.2f},ease:"none"}},{P(t + .8)});')
    texte = s.get("texte", "On *commence*")
    h1, j1, ats = texte_bloc(I, P, fx, "f", texte, _words(s), t, e, s.get("taille", 190), gris=False, poids=900)
    js += j1
    sous = ""
    if s.get("sous"):
        h2, j2, _ = texte_bloc(I, P, fx, "g", s["sous"], _words(s), max(W(s.get("sous_at"), ats[-1] + .3), t), e, 84, cles=s.get("cle_sous", ()), poids=800)
        sous = f'<div class="stsous">{h2}</div>'; js += j2
    mq = s.get("marque") or (TH.d.get("chaine") if TH else "") or "JC DIGITAL"
    at = max(W(s.get("marque_at"), (ats[-1] + .7)), t + .3)
    h += (f'<div class="stwrap">{h1}{sous}<div class="fnm" id="{I("m")}">{H.escape(mq)}</div></div>')
    js.append(f'gsap.set("#{I("m")}",{{opacity:0}});tl.fromTo("#{I("m")}",{{opacity:0,letterSpacing:"0.6em"}},{{opacity:1,letterSpacing:"0.12em",duration:.7,ease:"expo.out"}},{P(at)});')
    fx(ats[0], "whoosh")
    return h, js

def _natif(fn):
    def run(*a):
        global NATIF
        NATIF = True
        try: return fn(*a)
        finally: NATIF = False
    return run

STUDIO = {"phrase": _natif(k_phrase), "chiffre": _natif(k_chiffre), "capture3d": k_capture3d, "arc": k_arc, "horloge": k_horloge,
          "blocs": k_blocs, "cartes": k_cartes, "cubes": k_cubes, "calendrier": k_calendrier, "comparatif": k_comparatif,
          "fin": _natif(k_fin)}

STUDIO_CSS = r'''
.stwrap{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 120px;pointer-events:none}
.stx{font-family:"Montserrat";line-height:1.08;letter-spacing:-.035em;color:#1F1E1D}
.stw{display:inline-block;position:relative;white-space:nowrap}
.mfk-serif{font-family:"MFAccent";font-style:italic;font-weight:400;color:#F2C200;letter-spacing:-.01em;font-size:1.12em;line-height:.9;padding:0 .04em}
.mfk-couleur{color:#F2C200}
.mfk-surligne{color:#1F1E1D;z-index:0}
.sthl{position:absolute;left:-.06em;right:-.06em;bottom:.06em;height:.34em;background:#F2C200;opacity:.85;z-index:-1;transform-origin:0 50%;border-radius:.08em}
.stbar{position:absolute;left:-.04em;right:-.04em;top:52%;height:.09em;background:#E0493E;transform-origin:0 50%;border-radius:.05em}
.stic{display:inline-block;vertical-align:-.12em;margin-right:.12em;color:#F2C200}
.stsous{margin-top:18px}
.stsous .stx{letter-spacing:-.02em}
.stchip{margin-bottom:22px;padding:8px 20px;border-radius:999px;background:#FFFFFF;box-shadow:0 6px 24px rgba(0,0,0,.08);
  font:700 22px "MFBody";color:#1F1E1D;letter-spacing:.01em}
.stlight .stx{color:#FEFEFE}
.zrl{font-family:"Montserrat";font-weight:900;letter-spacing:-.04em;line-height:1;display:flex;justify-content:center;white-space:nowrap}
.rlp{display:inline-flex;overflow:hidden;white-space:nowrap}
.rlc{display:inline-block;position:relative;height:1em;overflow:hidden;overflow:clip;overflow-clip-margin:0;-webkit-mask-image:linear-gradient(transparent 0,#000 18%,#000 82%,transparent 100%)}
.rlz{visibility:hidden;font-style:normal}.rls{position:absolute;left:-.2em;right:-.2em;top:0;display:flex;flex-direction:column;align-items:center}.rls b{display:block;height:1em;font-weight:inherit}
.rlx{display:inline-block}
.c3st{position:absolute;inset:0;perspective:1700px;perspective-origin:50% 35%}
.c3{position:absolute;transform-origin:50% 100%;border-radius:22px;overflow:hidden;background:#FFFFFF;
  box-shadow:0 60px 120px rgba(0,0,0,.28),0 0 0 2px rgba(31,30,29,.06)}
.c3 img{display:block;width:100%}
.c3k{position:absolute;border:6px solid #E0493E;border-radius:14px;box-shadow:0 0 0 6px rgba(224,73,62,.18)}
.ac3{position:absolute;inset:0;perspective:1400px;perspective-origin:50% 42%}
.acr{position:absolute;left:50%;top:50%;transform-style:preserve-3d}
.acc{position:absolute;transform-style:preserve-3d}
.aci{width:100%;height:100%;border-radius:22px;overflow:visible;position:relative}
.aci img{width:100%;height:100%;object-fit:cover;border-radius:22px;box-shadow:0 30px 70px rgba(0,0,0,.45);display:block}
.acl{position:absolute;left:0;right:0;bottom:-58px;text-align:center;font:800 26px "MFBody";color:#FFFFFF;opacity:.9}
.mw3{position:absolute;inset:-200px;perspective:1600px;display:flex;align-items:center;justify-content:center}
.mw{display:grid;gap:34px;transform:rotateX(28deg) rotateZ(-9deg) scale(1.15)}
.mwc{border-radius:18px;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.4)}.mwc img{width:100%;height:100%;object-fit:cover;display:block}
.mwv{position:absolute;inset:0;background:radial-gradient(ellipse 60% 55% at 50% 50%,rgba(0,0,0,.25),rgba(0,0,0,.7))}
.hk{position:absolute;overflow:visible;filter:drop-shadow(0 24px 50px rgba(0,0,0,.25))}
.hkf{fill:#FFFFFF;stroke:#F2C200;stroke-width:5}
.hkt{stroke:#1F1E1D;stroke-width:3;stroke-linecap:round}
.hkm{stroke:#1F1E1D;stroke-width:3.2;stroke-linecap:round}
.hkh{stroke:#F2C200;stroke-width:5.5;stroke-linecap:round}
.hkc{fill:#F2C200}
.b3w{position:absolute}
.zb3{position:relative}
.b3t{position:absolute;transform:skewX(-45deg);transform-origin:0 100%}
.b3s{position:absolute;transform:skewY(-45deg);transform-origin:0 0}
.b3f{position:absolute;inset:0;display:flex;align-items:center;gap:18px;padding:0 30px;color:#FEFEFE;font:800 44px "MFBody";letter-spacing:-.01em;
  box-shadow:0 18px 40px rgba(0,0,0,.25)}
.zck{position:absolute;border-radius:34px;background:#FFFFFF;box-shadow:0 30px 70px rgba(0,0,0,.12),0 0 0 2px rgba(31,30,29,.05);
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;color:#1F1E1D}
.zck.hi{background:#F2C200;color:#FEFEFE;box-shadow:0 30px 80px rgba(242,194,0,.45)}
.zck.hi .mfk-serif,.zck.hi .mfk-couleur{color:#FEFEFE}
.ckl{font:800 44px "Montserrat";letter-spacing:-.03em}
.ckb{position:absolute;top:-30px;right:-18px;padding:10px 22px;border-radius:999px;background:#1F1E1D;color:#FEFEFE;font:800 26px "MFBody";transform:rotate(-6deg)}
.cbl{position:absolute;inset:0;width:1920px;height:1080px}.cbl line{stroke:#F2C200;stroke-width:6;stroke-linecap:round}
.cu{position:absolute}
.cuf{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#FEFEFE;box-shadow:0 24px 50px rgba(0,0,0,.3)}
.cun{position:absolute;left:-22px;top:-62px;width:54px;height:54px;border-radius:50%;background:#F2C200;color:#1F1E1D;
  display:flex;align-items:center;justify-content:center;font:900 30px "Montserrat"}
.cul{position:absolute;left:-80px;right:-80px;top:240px;text-align:center;font:800 46px "Montserrat";letter-spacing:-.03em;color:#1F1E1D}
.cl{position:absolute;top:470px;width:132px;display:flex;flex-direction:column;align-items:center;gap:16px}
.cld{font:700 26px "MFBody";color:#73726C}
.clb{width:132px;height:132px;border-radius:30px;border:4px solid #E3DFD4;background:#FFFFFF;display:flex;align-items:center;justify-content:center;color:#FEFEFE}
.clb span{transform:scale(0);display:flex}
.clb.on{background:#F2C200;border-color:#F2C200;box-shadow:0 16px 40px rgba(242,194,0,.4)}
.cln{font:800 40px "Montserrat";color:#1F1E1D}
.zcmp{position:absolute;top:380px;width:540px;height:300px;border-radius:30px;background:#FFFFFF;padding:36px 40px;
  box-shadow:0 30px 70px rgba(0,0,0,.25),0 0 0 2px rgba(31,30,29,.06);display:flex;flex-direction:column;gap:16px}
.cmph{display:flex;align-items:center;gap:16px;font:800 34px "MFBody";color:#1F1E1D}.cmph svg{color:#F2C200}
.cmpv{font:900 86px "Montserrat";letter-spacing:-.04em;color:#F2C200;line-height:1}
.cmps{font:600 28px "MFBody";color:#73726C}
.cmpx{position:absolute;left:885px;top:475px;width:150px;height:150px;border-radius:50%;display:flex;align-items:center;justify-content:center;
  background:#FFFFFF;box-shadow:0 20px 50px rgba(0,0,0,.25)}
.cmpx.croix{color:#E0493E;border:6px solid #E0493E}.cmpx.fleche{color:#F2C200}.cmpx b{font:900 54px "Montserrat";color:#F2C200}
.fni{position:absolute;width:420px;height:260px;border-radius:22px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.35)}
.fni img{width:100%;height:100%;object-fit:cover}
.fnm{margin-top:34px;font:900 40px "Montserrat";letter-spacing:.12em;color:#1F1E1D}
'''
