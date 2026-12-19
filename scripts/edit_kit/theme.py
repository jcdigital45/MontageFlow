# Recolours the kit's built-in look to the creator's brand/design.json.
# The kit is written in one reference palette (a warm light page, dark ink, a gold accent, white cards);
# every colour of that palette is moved to the creator's own: page -> background, ink -> text, gold -> accent.
# Real-app chrome (dark code windows, chat apps) and signal colours (red = wrong, green = ok) stay as they are.
import json, pathlib, re

REF_BG, REF_INK, REF_AC = (0xF5, 0xF4, 0xEE), (0x1F, 0x1E, 0x1D), (0xF2, 0xC2, 0x00)
# neutrals of the reference page (between page and ink) -> placed on the creator's page->text line
PAGE = ["F5F4EE", "EFECE4", "F1EEE6", "E7E3D8", "E3DFD4", "E4E1D8", "ECE9E1", "DAD6CB", "CFCBC0", "73726C", "A3A199", "4A4945", "1F1E1D"]
CARDS = ["FFFFFF", "FFF"]
# shades of the reference gold -> the same shade of the creator's accent
GOLDS = {"F2C200": 0.0, "EDE62A": 0.12, "E8B000": -0.08, "C99A00": -0.18, "B98500": -0.25, "FBF0CC": 0.8}

def _rgb(h):
    h = h.lstrip("#")
    if len(h) == 3: h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _hex(c): return "#%02X%02X%02X" % tuple(max(0, min(255, round(x))) for x in c)
def _mix(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b))
def _lum(c): return (.2126 * c[0] + .7152 * c[1] + .0722 * c[2]) / 255

# Styles MontageFlow prêts à l'emploi : couleurs, polices, fond animé, transition et sous-titres.
# design.json -> "style": "<nom>" ; chaque valeur écrite dans design.json remplace celle du style.
#   fond : blobs (taches de lumière qui dérivent), grille (grille néon en perspective), papier (grain + filets),
#          formes (formes colorées qui flottent), motif (motif géométrique africain), aucun
#   fond aussi : aurore (bandes de lumière), particules (constellation), fleurs (fleurs en relief + anneaux, style creme)
#   fenetres : creme (fenêtres claires arrondies, étiquette en pastille) ; sinon fenêtres sombres du kit
#   transition : auto (coupe franche entre graphiques, transition_forte aux changements d'image), zoom, glisse, flou, coupe
#   sous_titres : pop, boite, souligne
STYLES = {
    "nuit":      {"background": "#0E0F14", "text": "#F5F5F7", "accent": "#F5B700", "accent_2": "#FF6B3D",
                  "font_title": "Montserrat Black", "font_body": "Montserrat Bold", "font_mono": "JetBrains Mono",
                  "fond": "blobs", "transition": "auto", "transition_forte": "zoom", "sous_titres": "pop"},
    "neon":      {"background": "#070B16", "text": "#EAF2FF", "accent": "#22D3EE", "accent_2": "#A855F7",
                  "font_title": "Space Grotesk Bold", "font_body": "Space Grotesk Medium", "font_mono": "JetBrains Mono",
                  "fond": "grille", "transition": "auto", "transition_forte": "flou", "sous_titres": "boite"},
    "editorial": {"background": "#F3EFE6", "text": "#141414", "accent": "#FF4D2E", "accent_2": "#1E3A8A",
                  "font_title": "Archivo Black", "font_body": "Archivo SemiBold", "font_mono": "JetBrains Mono",
                  "fond": "papier", "transition": "auto", "transition_forte": "glisse", "sous_titres": "souligne"},
    "pop":       {"background": "#FFF4E0", "text": "#1B1530", "accent": "#7C3AED", "accent_2": "#FF4FA3",
                  "font_title": "Poppins Black", "font_body": "Poppins Bold", "font_mono": "JetBrains Mono",
                  "fond": "formes", "transition": "auto", "transition_forte": "zoom", "sous_titres": "boite"},
    "afro":      {"background": "#150D07", "text": "#FFF3E3", "accent": "#F59E0B", "accent_2": "#16A34A",
                  "font_title": "Montserrat Black", "font_body": "Montserrat Bold", "font_mono": "JetBrains Mono",
                  "fond": "motif", "transition": "auto", "transition_forte": "glisse", "sous_titres": "pop"},
    "creme":     {"background": "#FFF4E4", "text": "#3A2314", "accent": "#F28A1A", "accent_2": "#FBBF3C",
                  "font_title": "Bricolage Grotesque ExtraBold", "font_body": "Bricolage Grotesque Bold", "font_mono": "JetBrains Mono",
                  "fond": "fleurs", "transition": "auto", "transition_forte": "zoom", "sous_titres": "pop", "fenetres": "creme"},
    # styles « studio » : une idée à la fois en très grand, texte qui s'écrit mot à mot au rythme de la voix,
    # mot-clé dans une 2e police (font_accent), scènes 3D, enchaînements continus, pas de sous-titres (le texte À L'ÉCRAN est la voix)
    "studio":    {"background": "#F3F1EC", "text": "#151515", "accent": "#F04A23", "accent_2": "#F7A33B",
                  "font_title": "Inter Black", "font_body": "Inter Bold", "font_mono": "JetBrains Mono", "font_accent": "Instrument Serif",
                  "mot_cle": "serif", "fond": "studio", "transition": "continu", "transition_forte": "continu", "sous_titres": "pop",
                  "sous_titres_actifs": False, "barre_progression": False, "fenetres": "creme"},
    "halo":      {"background": "#08090C", "text": "#F7F5F0", "accent": "#F7A21B", "accent_2": "#2BB3B1",
                  "font_title": "Poppins Black", "font_body": "Poppins Bold", "font_mono": "JetBrains Mono", "font_accent": "Poppins",
                  "mot_cle": "couleur", "fond": "halo", "transition": "continu", "transition_forte": "continu", "sous_titres": "pop",
                  "sous_titres_actifs": False, "barre_progression": False},
    "ciel":      {"background": "#FCFDFF", "text": "#16181D", "accent": "#2F6BFF", "accent_2": "#7AA7FF",
                  "font_title": "Figtree Bold", "font_body": "Figtree SemiBold", "font_mono": "JetBrains Mono", "font_accent": "Figtree",
                  "mot_cle": "couleur", "fond": "ciel", "transition": "continu", "transition_forte": "continu", "sous_titres": "pop",
                  "sous_titres_actifs": False, "barre_progression": False},
    "minimal":   {"background": "#F6F6F4", "text": "#141414", "accent": "#2563EB", "accent_2": "#0EA5E9",
                  "font_title": "Inter Black", "font_body": "Inter Bold", "font_mono": "JetBrains Mono",
                  "fond": "blobs", "transition": "auto", "transition_forte": "glisse", "sous_titres": "souligne"},
}
# polices livrées avec le skill (dossier polices/, sous-ensemble latin) : famille -> [(fichier, graisses)]
BUNDLED = {"Montserrat": [("montserrat-latin-wght-normal.woff2", "100 900")], "Inter": [("inter-latin-wght-normal.woff2", "100 900")],
           "Space Grotesk": [("space-grotesk-latin-wght-normal.woff2", "300 700")], "Archivo": [("archivo-latin-wght-normal.woff2", "100 900")],
           "JetBrains Mono": [("jetbrains-mono-latin-wght-normal.woff2", "100 800")],
           "Bricolage Grotesque": [("bricolage-grotesque-latin-wght-normal.woff2", "200 800")],
           "Instrument Serif": [("instrument-serif-latin-400-normal.woff2", "400"), ("instrument-serif-latin-400-italic.woff2", "400", "italic")],
           "Figtree": [("figtree-latin-wght-normal.woff2", "300 900")],
           "Poppins": [("poppins-latin-600-normal.woff2", "600"), ("poppins-latin-700-normal.woff2", "700"), ("poppins-latin-900-normal.woff2", "900")]}
DEFAULT_STYLE = "halo"   # sans design.json : le look studio le plus spectaculaire (nuit + halo, texte mot à mot)
NEUTRAL = STYLES["minimal"]

class Theme:
    def __init__(self, root):
        f = pathlib.Path(root) / "brand" / "design.json"
        d = json.loads(f.read_text(encoding="utf8")) if f.exists() else {}
        self.found = bool(d)
        self.style = d.get("style") or (None if d else DEFAULT_STYLE)
        if self.style and self.style not in STYLES:
            print(f"  ! style inconnu {self.style!r} (choix : {', '.join(STYLES)}) : style {DEFAULT_STYLE} utilisé"); self.style = DEFAULT_STYLE
        base = dict(STYLES[self.style]) if self.style else {"fond": "blobs", "transition": "auto", "transition_forte": "zoom", "sous_titres": "pop"}
        self.user = dict(d)   # ce que le créateur a écrit lui-même dans design.json
        base.update({k: v for k, v in d.items() if v is not None}); d = base
        self.fond, self.trans, self.cap_style = d.get("fond", "blobs"), d.get("transition", "auto"), d.get("sous_titres", "pop")
        self.trans_forte = d.get("transition_forte", "zoom") if d.get("transition", "auto") == "auto" else d.get("transition", "zoom")
        self.subs = d.get("sous_titres_actifs", True)
        self.fenetres = d.get("fenetres", "")
        self.progress = d.get("barre_progression", True)
        self.ac2 = _rgb(d.get("accent_2") or "#FF6B3D")
        self.bg, self.ink, self.ac = _rgb(d.get("background", "#F5F4EE")), _rgb(d.get("text", "#1F1E1D")), _rgb(d.get("accent", "#F2C200"))
        self.light = _lum(self.bg) > .5
        self.font_title = d.get("font_title", "Montserrat Black")
        self.font_body = d.get("font_body", "Montserrat Bold")
        self.font_mono = d.get("font_mono", "JetBrains Mono")
        self.font_accent = d.get("font_accent") or self.font_title   # 2e police, pour le mot-clé d'une phrase
        self.mot_cle = d.get("mot_cle", "couleur")                   # serif (italique accent) | couleur | surligne
        self.d = d
        self.map = {}
        span = sum((a - b) ** 2 for a, b in zip(REF_INK, REF_BG)) ** .5
        for h in PAGE:   # where the colour sits between the reference page (0) and ink (1)
            c = _rgb(h); k = sum((x - y) * (z - y) for x, y, z in zip(c, REF_BG, REF_INK)) / span ** 2
            self.map[h] = _hex(_mix(self.bg, self.ink, max(0.0, min(1.0, k))))
        card = (255, 255, 255) if self.light else _mix(self.bg, self.ink, .08)
        for h in CARDS: self.map[h] = _hex(card)
        for h, k in GOLDS.items():
            self.map[h] = _hex(_mix(self.ac, (255, 255, 255), k) if k > 0 else _mix(self.ac, (0, 0, 0), -k))
            if h == "FBF0CC": self.map[h] = _hex(_mix(self.bg, self.ac, .25))
        self.rgba = {REF_INK: self.ink, REF_AC: self.ac}

    def family(self, name):   # "Montserrat Black" -> "Montserrat"
        w = {"thin", "light", "regular", "medium", "semibold", "bold", "extrabold", "black"}
        p = name.split(); return " ".join(p[:-1]) if len(p) > 1 and p[-1].lower() in w else name

    def apply(self, text):
        def hx(m):
            h = m.group(1).upper(); return self.map.get(h, m.group(0))
        text = re.sub(r"#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b", hx, text)
        def rg(m):
            c = tuple(int(x) for x in m.group(1).split(",")); new = self.rgba.get(c)
            return f"rgba({new[0]},{new[1]},{new[2]},{m.group(2)})" if new else m.group(0)
        text = re.sub(r"rgba\(\s*(\d+\s*,\s*\d+\s*,\s*\d+)\s*,\s*([\d.]+)\s*\)", lambda m: rg(m) if m else m, text)
        title, mono = self.family(self.font_title), self.family(self.font_mono)
        return (text.replace('"Montserrat"', f'"{title}"').replace('"JetBrains Mono"', f'"{mono}"')
                .replace('"MFBody"', f'"{self.family(self.font_body)}"').replace('"MFAccent"', f'"{self.family(self.font_accent)}"'))

    def font_link(self):
        fams = dict.fromkeys([self.family(self.font_title), self.family(self.font_body), self.family(self.font_mono)])
        return "\n      ".join(f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={f.replace(" ", "+")}&display=block" />' for f in fams)

    def font_css(self, project_dir):
        """Polices : d'abord celles livrées avec MontageFlow (polices/, OFL, rendu identique partout, même hors ligne),
        sinon téléchargement Google Fonts en local pour un rendu déterministe."""
        import urllib.request, shutil
        fams = list(dict.fromkeys([self.family(self.font_title), self.family(self.font_body), self.family(self.font_mono), self.family(self.font_accent)]))
        fdir = pathlib.Path(project_dir) / "assets" / "fonts"
        fdir.mkdir(parents=True, exist_ok=True)
        pol = pathlib.Path(__file__).resolve().parent.parent.parent / "polices"
        local_blocks, rest = [], []
        for fam in fams:
            files = BUNDLED.get(fam)
            if files and all((pol / x[0]).exists() for x in files):
                for f, w, *st in files:
                    shutil.copy2(pol / f, fdir / f)
                    local_blocks.append(f"@font-face {{ font-family: '{fam}'; font-style: {st[0] if st else 'normal'}; font-weight: {w}; font-display: block; "
                                        f"src: url('assets/fonts/{f}') format('woff2'); }}")
            else: rest.append(fam)
        fams = rest
        ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
        css_blocks, fallback_links = [], []
        for fam in fams:
            slug = fam.replace(" ", "+")
            css_text = None
            for suffix in (":wght@400;500;600;700;800;900", ":wght@400;700", ""):
                url = f"https://fonts.googleapis.com/css2?family={slug}{suffix}&display=block"
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": ua})
                    with urllib.request.urlopen(req, timeout=6) as r:
                        css_text = r.read().decode("utf8")
                        break
                except Exception:
                    continue
            if not css_text:
                fallback_links.append(f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={slug}&display=block" />')
                continue
            def _save_font(m):
                u = m.group(1)
                name = re.sub(r"[^a-zA-Z0-9._-]", "_", fam) + "_" + u.rsplit("/", 1)[-1]
                dst = fdir / name
                if not dst.exists():
                    try:
                        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": ua}), timeout=8) as r:
                            dst.write_bytes(r.read())
                    except Exception:
                        return m.group(0)
                return f'url("assets/fonts/{name}")'
            css_blocks.append(re.sub(r"url\((https://[^)]+)\)", _save_font, css_text))
        out = "\n      ".join(fallback_links)
        css_blocks = local_blocks + css_blocks
        if css_blocks:
            out += ("\n      " if out else "") + "<style>\n" + "\n".join(css_blocks) + "\n      </style>"
        return out
