# MontageFlow : types de plans « data » (compteur, donut, courbe, classement).
# Règle de synchro (chart-animation / talking-head-b-roll, iart-ai, MIT) : la structure du graphique arrive
# un peu avant, la VALEUR FINALE se pose exactement sur le mot qui la prononce (jamais avant).
# Palette de référence du kit (recolorée par theme.py) : encre #1F1E1D, accent #F2C200, gris #73726C, filets #E3DFD4, cartes #FFFFFF.
import html as H

def _fmt(v, dec=0):
    s = f"{v:,.{dec}f}".replace(",", " ").replace(".", ",")
    return s

def _count_js(I, el, start, end, at, dur, dec, prefix, suffix):
    """compte de start à end ; la valeur finale tombe pile sur `at` (le mot)"""
    o = I(el)
    return (f'(function(){{var o={{v:{start}}},e=document.getElementById("{o}");'
            f'function f(x){{var s=x.toFixed({dec}).replace(".",",");return s.replace(/\\B(?=(\\d{{3}})+(?!\\d))/g," ");}}'
            f'e.textContent={prefix!r}+f({start})+{suffix!r};'
            f'tl.to(o,{{v:{end},duration:{dur:.2f},ease:"power2.out",onUpdate:function(){{e.textContent={prefix!r}+f(o.v)+{suffix!r};}}}},{at - dur:.3f});}})();')

def k_compteur(s, t, e, d, I, W, P, R, fx, t0):
    # gros chiffre qui compte jusqu'à sa valeur : valeur=12500, prefixe="", suffixe=" €", label="abonnés en 30 jours", at_word="abonnés"
    v = float(s["valeur"]); dec = s.get("decimales", 0 if v == int(v) else 1)
    pre, suf = s.get("prefixe", ""), s.get("suffixe", "")
    hit = max(W(s.get("at_word"), t + 1.0), t + .6); dur = min(3.2, max(.5, hit - t - .3))   # le chiffre roule jusqu'au mot
    sz = s.get("taille", 230)   # taille du chiffre en px (réduire pour un nombre long : « 10 milliards » -> 170)
    h = (f'<div class="cpt" id="{I("w")}"><div class="cptn" id="{I("n")}" style="font-size:{sz}px">{H.escape(pre)}0{H.escape(suf)}</div>'
         f'<div class="cptl" id="{I("l")}">{H.escape(s.get("label", ""))}</div><div class="cptb" id="{I("b")}"></div></div>')
    js = [f'tl.fromTo("#{I("w")}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.35,ease:"expo.out"}},{P(t)});',
          _count_js(I, "n", s.get("depart", 0), v, R(hit), dur, dec, pre, suf),
          f'gsap.set("#{I("b")}",{{scaleX:0}});tl.to("#{I("b")}",{{scaleX:1,duration:{dur:.2f},ease:"power2.out"}},{R(hit) - dur:.3f});',
          f'tl.fromTo("#{I("n")}",{{scale:1}},{{scale:1.08,duration:.12,yoyo:true,repeat:1,ease:"power2.out"}},{R(hit):.3f});',
          f'tl.fromTo("#{I("l")}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3}},{P(t + .25)});']
    fx(hit, "ding")
    return h, js

def k_donut(s, t, e, d, I, W, P, R, fx, t0):
    # anneau de pourcentage : pourcent=73, label="des vues viennent des Shorts", at_word="Shorts"
    pc = max(0.0, min(100.0, float(s["pourcent"]))); hit = max(W(s.get("at_word"), t + 1.0), t + .6); dur = min(1.8, max(.5, hit - t - .4))
    r = 210; c = 2 * 3.14159265 * r
    h = (f'<div class="dnt" id="{I("w")}"><svg viewBox="0 0 520 520" class="dnts"><circle cx="260" cy="260" r="{r}" class="dntbg"/>'
         f'<circle id="{I("a")}" cx="260" cy="260" r="{r}" class="dntfg" stroke-dasharray="{c:.1f}" stroke-dashoffset="{c:.1f}"/></svg>'
         f'<div class="dntn" id="{I("n")}">0 %</div></div><div class="dntl" id="{I("l")}">{H.escape(s.get("label", ""))}</div>')
    js = [f'tl.fromTo("#{I("w")}",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.4,ease:"back.out(1.6)"}},{P(t)});',
          f'tl.to("#{I("a")}",{{attr:{{"stroke-dashoffset":{c * (1 - pc / 100):.1f}}},duration:{dur:.2f},ease:"power2.out"}},{R(hit) - dur:.3f});',
          _count_js(I, "n", 0, pc, R(hit), dur, 0 if pc == int(pc) else 1, "", " %"),
          f'tl.fromTo("#{I("l")}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3}},{P(t + .3)});']
    fx(hit, "ding")
    return h, js

def k_courbe(s, t, e, d, I, W, P, R, fx, t0):
    # courbe qui se trace : points=[("jan", 120), ("fév", 340), ("mars", 900)], titre="abonnés", at_word="900", suffixe=""
    pts = s["points"]; vals = [float(v) for _, v in pts]; mx, mn = max(vals), min(0.0, min(vals))
    X0, X1, Y0, Y1 = 300, 1620, 800, 260
    xy = [(X0 + (X1 - X0) * i / max(1, len(pts) - 1), Y0 - (Y0 - Y1) * (v - mn) / ((mx - mn) or 1)) for i, v in enumerate(vals)]
    dpath = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in xy)
    area = dpath + f" L{xy[-1][0]:.0f} {Y0} L{xy[0][0]:.0f} {Y0} Z"
    hit = max(W(s.get("at_word"), t + 1.6), t + .9); dur = min(1.6, max(.7, hit - t - .2))
    lab = "".join(f'<text x="{x:.0f}" y="{Y0 + 56}" class="crbx">{H.escape(str(n))}</text>' for (n, _), (x, _) in zip(pts, xy))
    grid = "".join(f'<line x1="{X0}" x2="{X1}" y1="{Y0 - (Y0 - Y1) * k / 3:.0f}" y2="{Y0 - (Y0 - Y1) * k / 3:.0f}" class="crbg"/>' for k in range(4))
    dots = "".join(f'<circle id="{I(f"d{q}")}" cx="{x:.0f}" cy="{y:.0f}" r="{16 if q == len(xy) - 1 else 10}" class="crbd{" last" if q == len(xy) - 1 else ""}"/>' for q, (x, y) in enumerate(xy))
    lx, ly = xy[-1]
    h = (f'<svg class="crb" id="{I("w")}" viewBox="0 0 1920 1080">{grid}'
         f'<path id="{I("ar")}" d="{area}" class="crba"/><path id="{I("p")}" d="{dpath}" class="crbl" pathLength="1000" stroke-dasharray="1000" stroke-dashoffset="1000"/>'
         f'{dots}{lab}</svg>'
         f'<div class="crbt" id="{I("t")}">{H.escape(s.get("titre", ""))}</div>'
         f'<div class="crbv" id="{I("v")}" style="left:{min(lx, 1500):.0f}px;top:{max(ly - 150, 60):.0f}px">{H.escape(s.get("prefixe", ""))}{_fmt(vals[-1], 0 if vals[-1] == int(vals[-1]) else 1)}{H.escape(s.get("suffixe", ""))}</div>')
    js = [f'tl.fromTo(["#{I("w")}","#{I("t")}"],{{opacity:0}},{{opacity:1,duration:.3}},{P(t)});',
          f'gsap.set("#{I("ar")}",{{opacity:0}});tl.to("#{I("p")}",{{attr:{{"stroke-dashoffset":0}},duration:{dur:.2f},ease:"power1.inOut"}},{R(hit) - dur:.3f});',
          f'tl.to("#{I("ar")}",{{opacity:1,duration:.5}},{R(hit) - .3:.3f});']
    for q in range(len(xy)):
        at = hit - dur + dur * q / max(1, len(xy) - 1)
        js.append(f'gsap.set("#{I(f"d{q}")}",{{scale:0,transformOrigin:"50% 50%"}});tl.to("#{I(f"d{q}")}",{{scale:1,duration:.2,ease:"back.out(2)"}},{R(at):.3f});')
    js.append(f'tl.fromTo("#{I("v")}",{{opacity:0,y:20,scale:.8}},{{opacity:1,y:0,scale:1,duration:.3,ease:"back.out(1.8)"}},{R(hit):.3f});')
    fx(hit, "pop")
    return h, js

def k_classement(s, t, e, d, I, W, P, R, fx, t0):
    # barres horizontales classées : items=[("YouTube", 62), ("TikTok", 25), ("Facebook", 13)], titre="d'où viennent mes vues",
    # gagnant=0 (index mis en avant), at_word="YouTube", suffixe=" %"
    items = sorted(s["items"], key=lambda x: -float(x[1])) if s.get("trier", True) else s["items"]
    mx = max(float(v) for _, v in items) or 1; n = len(items); g = s.get("gagnant", 0)
    rowh = min(130, 620 // max(1, n)); top0 = 330 if s.get("titre") else 260
    hit = max(W(s.get("at_word"), t + 1.0), t + .6)
    h = f'<div class="clst" id="{I("t")}">{H.escape(s.get("titre", ""))}</div>' if s.get("titre") else ""
    js = [f'tl.fromTo("#{I("t")}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3}},{P(t)});'] if s.get("titre") else []
    suf = s.get("suffixe", "")
    for q, (lab, v) in enumerate(items):
        y = top0 + q * rowh; w_ = max(30, round(1000 * float(v) / mx))
        h += (f'<div class="clsl" style="top:{y}px;height:{rowh - 26}px">{H.escape(str(lab))}</div>'
              f'<div class="clsb{" win" if q == g else ""}" id="{I(f"b{q}")}" style="top:{y}px;height:{rowh - 26}px;width:{w_}px"></div>'
              f'<div class="clsv" id="{I(f"v{q}")}" style="top:{y}px;height:{rowh - 26}px;left:{620 + w_ + 24}px">{_fmt(float(v), 0 if float(v) == int(float(v)) else 1)}{H.escape(suf)}</div>')
        st = t + .25 + q * .08   # cascade : 80 ms entre barres, < 500 ms au total
        js.append(f'gsap.set("#{I(f"b{q}")}",{{scaleX:0}});tl.to("#{I(f"b{q}")}",{{scaleX:1,duration:.6,ease:"power3.out"}},{P(st)});'
                  f'tl.fromTo("#{I(f"v{q}")}",{{opacity:0}},{{opacity:1,duration:.25}},{P(st + .45)});')
    js.append(f'tl.fromTo("#{I(f"b{g}")}",{{filter:"brightness(1)"}},{{filter:"brightness(1.25)",duration:.15,yoyo:true,repeat:1}},{R(hit):.3f});')
    fx(t + .25, "pop"); fx(hit, "ding")
    return h, js

PRO_CSS = r'''
.cpt { position: absolute; left: 0; right: 0; top: 250px; text-align: center; }
.cptn { font: 900 230px/1 "Montserrat"; letter-spacing: -.04em; color: #1F1E1D; display: inline-block; }
.cptl { margin-top: 34px; font: 700 50px "Montserrat"; color: #73726C; }
.cptb { width: 520px; height: 14px; margin: 40px auto 0; border-radius: 7px; background: linear-gradient(90deg, #E8B000, #F2C200); transform-origin: 0 50%; }
.dnt { position: absolute; left: 700px; top: 170px; width: 520px; height: 520px; }
.dnts { width: 100%; height: 100%; transform: rotate(-90deg); }
.dntbg { fill: none; stroke: #E3DFD4; stroke-width: 54; }
.dntfg { fill: none; stroke: #F2C200; stroke-width: 54; stroke-linecap: round; }
.dntn { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font: 900 130px "Montserrat"; color: #1F1E1D; letter-spacing: -.03em; }
.dntl { position: absolute; left: 160px; right: 160px; top: 740px; text-align: center; font: 700 50px "Montserrat"; color: #1F1E1D; }
.crb { position: absolute; inset: 0; width: 1920px; height: 1080px; overflow: visible; }
.crbg { stroke: #E3DFD4; stroke-width: 2; stroke-dasharray: 6 10; }
.crbl { fill: none; stroke: #F2C200; stroke-width: 12; stroke-linecap: round; stroke-linejoin: round; }
.crba { fill: rgba(242,194,0,.14); stroke: none; }
.crbd { fill: #FFFFFF; stroke: #F2C200; stroke-width: 6; } .crbd.last { fill: #F2C200; }
.crbx { font: 600 34px "JetBrains Mono", monospace; fill: #73726C; text-anchor: middle; }
.crbt { position: absolute; left: 300px; top: 130px; font: 800 54px "Montserrat"; color: #1F1E1D; }
.crbv { position: absolute; padding: 14px 30px; border-radius: 20px; background: #F2C200; color: #1F1E1D; font: 900 64px "Montserrat"; transform: translateX(-50%); white-space: nowrap; box-shadow: 0 20px 50px rgba(31,30,29,.18); }
.clst { position: absolute; left: 260px; top: 150px; font: 800 58px "Montserrat"; color: #1F1E1D; }
.clsl { position: absolute; left: 160px; width: 430px; display: flex; align-items: center; justify-content: flex-end; font: 800 46px "Montserrat"; color: #1F1E1D; text-align: right; }
.clsb { position: absolute; left: 620px; border-radius: 18px; background: #E3DFD4; transform-origin: 0 50%; }
.clsb.win { background: linear-gradient(90deg, #E8B000, #F2C200); box-shadow: 0 0 60px rgba(242,194,0,.35); }
.clsv { position: absolute; display: flex; align-items: center; font: 900 50px "Montserrat"; color: #1F1E1D; white-space: nowrap; }
'''

PRO = {"compteur": k_compteur, "donut": k_donut, "courbe": k_courbe, "classement": k_classement}

# ---------------------------------------------------------------------------------------------
# Icônes au trait (24x24, stroke currentColor) pour les cartes d'étapes et les scènes
ICONS = {
    "installer": '<path d="M12 3v12m0 0-5-5m5 5 5-5M4 19h16"/>',
    "connecter": '<path d="M9 7V3m6 4V3M7 7h10v4a5 5 0 0 1-10 0V7zm5 9v5"/>',
    "configurer": '<path d="M4 6h10m4 0h2M4 12h4m4 0h8M4 18h12m4 0h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
    "lancer": '<path d="M12 2c3 2 5 6 4 11l-4 3-4-3c-1-5 1-9 4-11zm0 6.5a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3zM8 13l-3 4 4-1m7-3 3 4-4-1m-3 3v3"/>',
    "reglage": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3m0 14v3M2 12h3m14 0h3M4.9 4.9l2.1 2.1m10 10 2.1 2.1M4.9 19.1 7 17m10-10 2.1-2.1"/>',
    "cle": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9m-4 4 3 3m-6 0 2 2"/>',
    "terminal": '<rect x="3" y="4" width="18" height="16" rx="3"/><path d="m7 9 3 3-3 3m5 0h5"/>',
    "nuage": '<path d="M7 18h10a4 4 0 0 0 .5-8A6 6 0 0 0 6 9.5 4.3 4.3 0 0 0 7 18z"/>',
    "cadenas": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "eclair": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/>',
    "code": '<path d="m8 8-4 4 4 4m8-8 4 4-4 4M14 4l-4 16"/>',
    "dossier": '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7z"/>',
    "lecture": '<path d="M8 5v14l11-7L8 5z"/>',
    "etoile": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1-5.4-2.9-5.4 2.9 1-6.1-4.4-4.3 6.1-.9L12 3z"/>',
    "argent": '<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.5-1-1.6-1.5-3-1.5-1.8 0-3 .9-3 2s1 1.7 3 2 3 .9 3 2-1.2 2-3 2c-1.5 0-2.6-.6-3.1-1.6M12 6v2m0 8v2"/>',
    "check": '<path d="m5 12 5 5 9-10"/>', "croix": '<path d="M6 6l12 12M18 6 6 18"/>',
}
def icon(name, size=60, extra=""):
    path = ICONS.get(name, ICONS["etoile"])
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round"{extra}>{path}</svg>')

def k_badge(s, t, e, d, I, W, P, R, fx, t0):
    # badge massif façon logiciel de design (poignées aux coins) : texte="100 $", sous="par mois", etiquette="Abonnement", at_word="100"
    at = max(W(s.get("at_word"), t + .25), t + .1)
    chip = f'<div class="bdgc" id="{I("c")}">{H.escape(s["etiquette"])}</div>' if s.get("etiquette") else ""
    sous = "".join(f'<span class="bdgl" id="{I(f"l{i}")}">{H.escape(ch) if ch != " " else "&nbsp;"}</span>' for i, ch in enumerate(s.get("sous", "").upper()))
    hd = "".join(f'<i class="bdgh" id="{I(f"h{q}")}" style="{pos}"></i>' for q, pos in enumerate(("left:-14px;top:-14px", "right:-14px;top:-14px", "left:-14px;bottom:-14px", "right:-14px;bottom:-14px")))
    h = (f'<div class="bdg" id="{I("w")}">{chip}<div class="bdgb" id="{I("b")}"><span class="bdgt" style="font-size:{s.get("taille", 220)}px">{H.escape(s["texte"])}</span>{hd}</div>'
         f'<div class="bdgs">{sous}</div></div>')
    js = []
    if chip: js.append(f'tl.fromTo("#{I("c")}",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{P(t)});')
    js.append(f'tl.fromTo("#{I("b")}",{{opacity:0,scale:.6,rotation:-4}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.2)"}},{R(at):.3f});')
    js.append(f'tl.fromTo(".bdgh",{{scale:0}},{{scale:1,duration:.2,ease:"back.out(3)",stagger:.05}},{R(at + .25):.3f});')
    if sous: js.append(f'tl.fromTo("#{I("w")} .bdgl",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.25,stagger:{min(.04, .4 / max(1, len(s.get("sous", "")))):.3f}}},{R(at + .3):.3f});')
    fx(at, "pop")
    return h, js

def k_etapes(s, t, e, d, I, W, P, R, fx, t0):
    # FIL ROUGE : les mêmes cartes d'étapes reviennent d'un plan à l'autre avec leur état.
    # ETAPES = [("Installer", "installer"), ("Connecter", "connecter"), ...] dans shots.py (ou items=)
    # options : faites=2 (étapes cochées dès le début), coche=[("mot", index), ...] (cocher sur un mot),
    #           actuelle=1 (étape mise en avant), cassee=2 + cassee_at="sautez" (l'étape tombe), alerte="ça ne marchera pas"
    items = s.get("items") or getattr(_S_(), "ETAPES", [])
    n = len(items); cw = 300 if n <= 4 else (250 if n <= 5 else 210); gap = 40; x0 = (1920 - (n * cw + (n - 1) * gap)) / 2; y0 = 250
    faites = s.get("faites", 0); act = s.get("actuelle"); br = s.get("cassee")
    h = ""; js = []
    line_y = y0 + 400
    h += f'<div class="etl" style="left:{x0 + cw / 2:.0f}px;width:{(n - 1) * (cw + gap):.0f}px;top:{line_y}px"><i id="{I("fill")}" style="width:{100 * max(0, faites - 1) / max(1, n - 1):.1f}%"></i></div>'
    for q, (lab, ic) in enumerate(items):
        x = x0 + q * (cw + gap); done = q < faites
        cls = "etc" + (" done" if done else "") + (" cur" if q == act else "")
        h += (f'<div class="{cls}" id="{I(f"c{q}")}" style="left:{x:.0f}px;top:{y0}px;width:{cw}px">'
              f'<div class="etn">ÉTAPE {q + 1}</div><div class="eti">{icon(ic, 96)}</div><div class="etlb">{H.escape(lab)}</div>'
              f'<div class="etx" id="{I(f"x{q}")}">{icon("croix", 34)}</div></div>'
              f'<div class="etd{" on" if done else ""}" id="{I(f"d{q}")}" style="left:{x + cw / 2 - 22:.0f}px;top:{line_y - 20}px">{icon("check", 26)}</div>')
        js.append(f'tl.fromTo("#{I(f"c{q}")}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{P(t + .05 + q * .07)});')
    for cue, q in s.get("coche", []):
        at = W(cue, t + .6)
        js.append(f'tl.to("#{I(f"d{q}")}",{{backgroundColor:"#F2C200",borderColor:"#F2C200",color:"#FFFFFF",duration:.15}},{R(at):.3f});'
                  f'tl.fromTo("#{I(f"d{q}")}",{{scale:1}},{{scale:1.3,duration:.12,yoyo:true,repeat:1,ease:"power2.out"}},{R(at):.3f});'
                  f'tl.to("#{I(f"c{q}")}",{{boxShadow:"0 0 0 4px #F2C200, 0 30px 70px rgba(242,194,0,.35)",duration:.2}},{R(at):.3f});'
                  f'tl.to("#{I("fill")}",{{width:"{100 * q / max(1, n - 1):.1f}%",duration:.4,ease:"power2.out"}},{R(at - .1):.3f});')
        fx(at, "ding")
    if br is not None:
        at = W(s.get("cassee_at"), t + 1.0)
        js.append(f'tl.to("#{I(f"c{br}")}",{{rotation:9,y:-30,opacity:.55,filter:"grayscale(1)",duration:.4,ease:"back.out(2)"}},{R(at):.3f});'
                  f'tl.fromTo("#{I(f"x{br}")}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(3)"}},{R(at + .1):.3f});')
        fx(at, "error")
        if s.get("alerte"):
            al = W(s.get("alerte_at"), at + .5)
            h += f'<div class="eta" id="{I("al")}">{icon("croix", 26)}{H.escape(s["alerte"].upper())}</div>'
            js.append(f'tl.fromTo("#{I("al")}",{{opacity:0,scale:.6,rotation:-6}},{{opacity:1,scale:1,rotation:-3,duration:.3,ease:"back.out(2.5)"}},{R(al):.3f});')
    return h, js

import re as _re
def k_scene(s, t, e, d, I, W, P, R, fx, t0):
    # SCÈNE SUR MESURE : quand aucun plan tout fait ne colle. html=, css=, js= écrits pour la vidéo.
    #  {id}  -> préfixe unique du plan (à mettre devant chaque id : id="{id}boite", "#{id}boite")
    #  @mot  -> instant (dans la timeline) où ce mot est prononcé dans le plan ; @debut / @fin -> début / fin du plan
    #  sons=[("pop", "mot"), ...] ; tout en coordonnées 1920x1080, couleurs de la palette de référence pour suivre le style
    pre = I("")
    def tm(m):
        w = m.group(1)
        if w == "debut": return f"{R(t):.3f}"
        if w == "fin": return f"{R(e):.3f}"
        return f"{R(W(w, t + .3)):.3f}"
    html_ = s.get("html", "").replace("{id}", pre)
    css = s.get("css", "").replace("{id}", pre)
    code = _re.sub(r"@([\wÀ-ÿ'’-]+)", tm, s.get("js", "").replace("{id}", pre))
    if _re.search(r"https?://", html_ + css): print(f"  ! scène {s['at']!r} : pas de ressource en ligne (http) — mettre les fichiers dans assets/")
    for snd, cue in s.get("sons", []): fx(W(cue, t + .3), snd)
    h = (f"<style>{css}</style>" if css else "") + html_
    return h, [code] if code else []

_S_ = lambda: __import__("sys").modules["shots"]

PRO_CSS += r'''
.bdg { position: absolute; left: 0; right: 0; top: 250px; display: flex; flex-direction: column; align-items: center; }
.bdgc { padding: 8px 26px; border-radius: 999px; background: #FFFFFF; border: 2px solid #E3DFD4; font: 800 30px "Montserrat"; color: #1F1E1D; margin-bottom: 34px; }
.bdgb { position: relative; padding: 26px 70px 34px; background: #1F1E1D; border-radius: 10px; box-shadow: 0 30px 80px rgba(31,30,29,.3); }
.bdgt { font: 900 190px/1 "Montserrat"; letter-spacing: -.03em; background: linear-gradient(180deg, #FFE27A, #F2C200 55%, #E8B000); -webkit-background-clip: text; background-clip: text; color: transparent; }
.bdgh { position: absolute; width: 26px; height: 26px; background: #FFFFFF; border: 4px solid #1F1E1D; border-radius: 4px; }
.bdgs { margin-top: 40px; font: 800 44px "Montserrat"; letter-spacing: .35em; color: #1F1E1D; }
.etc { position: absolute; height: 330px; border-radius: 28px; background: #FFFFFF; box-shadow: 0 24px 60px rgba(31,30,29,.16), 0 0 0 2px #E3DFD4; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; color: #1F1E1D; }
.etc.cur { box-shadow: 0 0 0 4px #F2C200, 0 30px 70px rgba(242,194,0,.35); }
.etn { position: absolute; top: 18px; font: 800 18px "Montserrat"; letter-spacing: .18em; color: #F2C200; }
.eti { margin-top: 18px; color: #1F1E1D; } .etlb { font: 800 40px "Montserrat"; }
.etx { position: absolute; right: -18px; top: -18px; width: 56px; height: 56px; border-radius: 50%; background: #E03131; color: #FFFFFF; display: flex; align-items: center; justify-content: center; opacity: 0; }
.etl { position: absolute; height: 6px; border-radius: 3px; background: #E3DFD4; } .etl i { display: block; height: 100%; border-radius: 3px; background: #F2C200; }
.etd { position: absolute; width: 44px; height: 44px; border-radius: 50%; background: #FFFFFF; border: 4px solid #E3DFD4; color: transparent; display: flex; align-items: center; justify-content: center; }
.etd.on { background: #F2C200; border-color: #F2C200; color: #FFFFFF; }
.eta { position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; top: 160px; display: flex; align-items: center; gap: 10px; padding: 12px 28px; border-radius: 999px; background: #E03131; color: #FFFFFF; font: 900 30px "Montserrat"; letter-spacing: .04em; white-space: nowrap; }
'''
PRO.update({"badge": k_badge, "etapes": k_etapes, "scene": k_scene})
