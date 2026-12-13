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
