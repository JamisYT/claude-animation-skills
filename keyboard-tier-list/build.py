#!/usr/bin/env python3
"""Builds the keyboard tier list TikTok slides as HTML (slides/*.html).

Run:  python3 build.py && node render.js   ->  out/01-cover.png ... 07-final.png

Font: the headline face is "Druk Wide". Drop DrukWide-Bold.otf (or .woff2) into
fonts/ and it is used automatically; otherwise Archivo Expanded Black stands in.
Photos: drop a PNG/JPG into photos/<id>.png (ids below, e.g. photos/wooting.png)
and that card shows the photo instead of the drawn keyboard.
"""
import os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
ORANGE = "#FF6A13"
BG = "#2A2A2C"
INK = "#1E1E20"

# ---------------------------------------------------------------- keyboards
def _main60(y0, wide_right=False):
    """60% alpha block, 15u wide. Returns list of (x, y, w, h, kind)."""
    rows = [
        [(1, "esc")] + [(1, "a")] * 12 + [(2, "m")],
        [(1.5, "m")] + [(1, "a")] * 12 + [(1.5, "m")],
        [(1.75, "m")] + [(1, "a")] * 11 + [(2.25, "enter")],
        [(2.25, "m")] + [(1, "a")] * 10 + [(2.75, "m")],
        [(1.25, "m")] * 3 + [(6.25, "space")] + [(1.25, "m")] * 4,
    ]
    keys = []
    for r, row in enumerate(rows):
        x = 0
        for w, k in row:
            keys.append((x, y0 + r, w, 1, k))
            x += w
    return keys


def _frow(starts, y=0):
    keys = [(0, y, 1, 1, "esc")]
    for s in starts:
        keys += [(s + i, y, 1, 1, "m" if s == starts[1] else "a") for i in range(4)]
    return keys


def layout(name):
    if name == "60":
        return _main60(0), 15, 5
    if name == "75":
        keys = _frow([1.5, 5.75, 10]) + [(15, 0, 1, 1, "m")]
        main = [k for k in _main60(1.25) if not (k[1] >= 4.25)]  # keep rows 0-2
        main += [(15, 1.25 + r, 1, 1, "m") for r in range(3)]
        y3, y4 = 4.25, 5.25
        row3 = [(2.25, "m")] + [(1, "a")] * 10 + [(1.75, "m"), (1, "arrow"), (1, "m")]
        row4 = [(1.25, "m")] * 3 + [(6.25, "space")] + [(1, "m")] * 3 + [(1, "arrow")] * 3
        for y, row in ((y3, row3), (y4, row4)):
            x = 0
            for w, k in row:
                main.append((x, y, w, 1, k)); x += w
        return keys + main, 16, 6.25
    if name in ("tkl", "full"):
        keys = _frow([2, 6.5, 11]) + [(15.25 + i, 0, 1, 1, "m") for i in range(3)]
        keys += _main60(1.25)
        keys += [(15.25 + i, 1.25 + r, 1, 1, "m") for r in range(2) for i in range(3)]
        keys += [(16.25, 4.25, 1, 1, "arrow")] + [(15.25 + i, 5.25, 1, 1, "arrow") for i in range(3)]
        width = 18.25
        if name == "full":
            nx = 18.5
            keys += [(nx + i, 1.25, 1, 1, "m") for i in range(4)]
            keys += [(nx + i, 2.25 + r, 1, 1, "a") for r in range(3) for i in range(3)]
            keys += [(nx + 3, 2.25, 1, 2, "m"), (nx + 3, 4.25, 1, 2, "enter")]
            keys += [(nx, 5.25, 2, 1, "a"), (nx + 2, 5.25, 1, 1, "a")]
            width = 22.5
        return keys, width, 6.25
    raise ValueError(name)


def keyboard_svg(lay, case, cap, mod, accent, low=False, glow=None, uid="k"):
    keys, kw, kh = layout(lay)
    U, pad = 40, 16
    cw, ch = kw * U + pad * 2, kh * U + pad * 2
    m = 70 if glow else 10
    vw, vh = cw + m * 2, ch + m * 2
    out = [f'<svg viewBox="0 0 {vw} {vh}" xmlns="http://www.w3.org/2000/svg">']
    if glow:
        stops = "".join(
            f'<stop offset="{i / max(1, len(glow) - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(glow))
        out.append(f'<defs><linearGradient id="g{uid}" x1="0" x2="1">{stops}</linearGradient>'
                   f'<filter id="b{uid}" x="-30%" y="-60%" width="160%" height="220%">'
                   f'<feGaussianBlur stdDeviation="26"/></filter></defs>')
        out.append(f'<rect x="{m - 14}" y="{m - 10}" width="{cw + 28}" height="{ch + 26}" rx="40" '
                   f'fill="url(#g{uid})" filter="url(#b{uid})" opacity=".95"/>')
    # case + shadow
    out.append(f'<rect x="{m + 4}" y="{m + 10}" width="{cw}" height="{ch}" rx="{18 if not low else 12}" fill="#000" opacity=".16"/>')
    out.append(f'<rect x="{m}" y="{m}" width="{cw}" height="{ch}" rx="{18 if not low else 12}" fill="{case}"/>')
    g = 3.2
    for x, y, w, h, k in keys:
        col = accent if k in ("esc", "enter") and accent else (mod if k in ("m", "arrow", "space") else cap)
        if k == "space" and accent and lay in ("60", "75"):
            col = mod
        px, py = m + pad + x * U + g, m + pad + y * U + g
        pw, ph = w * U - g * 2, h * U - g * 2
        if low:
            out.append(f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="5" fill="{col}"/>')
        else:
            out.append(f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="7" fill="{col}"/>')
            out.append(f'<rect x="{px + 4:.1f}" y="{py + 2.5:.1f}" width="{pw - 8:.1f}" height="{ph - 9:.1f}" rx="6" '
                       f'fill="#fff" opacity=".13"/>')
    out.append("</svg>")
    return "".join(out)


RGB = ["#ff2d55", "#ff9f0a", "#ffd60a", "#30d158", "#0a84ff", "#bf5af2"]

# ---------------------------------------------------------------- brands
def logo(id_):
    p = os.path.join(ROOT, "logos", id_ + ".svg")
    if os.path.exists(p):
        svg = open(p).read().replace("<svg ", f'<svg fill="{INK}" ')
        return f'<span class="logo-ico">{svg}</span>'
    return ""


B = {
    # id: brand, wordmark, model, verdict, keyboard
    "apple":    ("Apple", None, "Magic Keyboard", "Great for emails. Useless for gaming.",
                 dict(lay="full", case="#d9dade", cap="#fbfbfd", mod="#f1f1f4", accent=None, low=True)),
    "dell":     ("Dell", None, "KB216", "Office membrane. Mushy on every press.",
                 dict(lay="full", case="#202022", cap="#2e2e31", mod="#29292b", accent=None, low=True)),
    "noname":   ("No-Name", "NO-NAME", "$19 RGB Board", "Rainbow lights, two-week lifespan.",
                 dict(lay="full", case="#151516", cap="#2a2a2d", mod="#232325", accent=None, glow=RGB)),
    "redragon": ("Redragon", None, "K552 Kumara", "Cheap and loud. You get what you pay for.",
                 dict(lay="tkl", case="#18181a", cap="#2b2b2e", mod="#232326", accent="#d0021b", glow=["#ff1f1f", "#b30000", "#ff1f1f"])),
    "hyperx":   ("HyperX", None, "Alloy Origins", "Solid once. Hasn’t changed in years.",
                 dict(lay="full", case="#1b1b1d", cap="#2c2c2f", mod="#262628", accent=None, glow=["#ff2b2b", "#ff6a6a", "#ff2b2b"])),
    "msi":      ("MSI", None, "Vigor GK50", "Nobody buys MSI for the keyboard.",
                 dict(lay="full", case="#1a1a1c", cap="#2b2b2e", mod="#232326", accent=None, glow=["#ff3030", "#bf5af2", "#0a84ff"])),
    "logitech": ("Logitech G", "logitech G", "G915 X", "Gorgeous low-profile. Wildly overpriced.",
                 dict(lay="tkl", case="#232326", cap="#2f2f33", mod="#2a2a2e", accent=None, low=True, glow=["#00b8ff", "#bf5af2", "#ff2d55"])),
    "corsair":  ("Corsair", None, "K70 RGB Pro", "Built tough. iCUE software is pain.",
                 dict(lay="full", case="#151517", cap="#29292c", mod="#222225", accent=None, glow=RGB)),
    "steelseries": ("SteelSeries", None, "Apex Pro TKL", "Adjustable switches, premium tax.",
                 dict(lay="tkl", case="#141416", cap="#28282b", mod="#202023", accent=None, glow=["#ff9f0a", "#ff2d55", "#bf5af2"])),
    "razer":    ("Razer", None, "Huntsman V3 Pro", "Fast analog switches. A real esports pick.",
                 dict(lay="tkl", case="#151517", cap="#28282b", mod="#202023", accent=None, glow=["#44d62c", "#00e0ff", "#44d62c"])),
    "aula":     ("Aula", "AULA", "F75", "The budget king. Sounds like $200.",
                 dict(lay="75", case="#e9e9ec", cap="#fbfbfc", mod="#c9ccd3", accent="#3a6df0")),
    "ducky":    ("Ducky", "Ducky", "One 3", "Built like a tank. Typing heaven.",
                 dict(lay="tkl", case="#e4e4e7", cap="#f6f6f7", mod="#b7c6bd", accent="#f2c230")),
    "wooting":  ("Wooting", "wooting", "80HE", "Rapid-trigger GOAT. The pros’ pick.",
                 dict(lay="75", case="#121214", cap="#262629", mod="#1d1d20", accent=ORANGE, glow=["#ff2d95", "#7b5cff", "#00c8ff", "#ff2d95"])),
    "keychron": ("Keychron", "Keychron", "Q1 HE", "Aluminum, hot-swap, insane value.",
                 dict(lay="75", case="#8e9096", cap="#e6e6e8", mod="#5b5d63", accent="#e8512a")),
}

TIERS = [
    ("trash", "TRASH", "Do not buy. Seriously.", ["apple", "dell", "noname"]),
    ("c", "C", "It types. That’s about it.", ["redragon", "hyperx", "msi"]),
    ("b", "B", "Solid. But you’re paying for the logo.", ["logitech", "corsair", "steelseries"]),
    ("a", "A", "Almost perfect.", ["razer", "aula", "ducky"]),
    ("s", "S", "The endgame.", ["wooting", "keychron"]),
]


def brand_mark(id_, size="md"):
    name, word, *_ = B[id_]
    ico = logo(id_)
    if ico:
        return f'<div class="mark {size}">{ico}<span class="mark-name">{html.escape(name)}</span></div>'
    return f'<div class="mark {size}"><span class="wordmark">{html.escape(word or name)}</span></div>'


def visual(id_, uid):
    for ext in ("png", "jpg", "jpeg", "webp"):
        p = os.path.join(ROOT, "photos", f"{id_}.{ext}")
        if os.path.exists(p):
            return f'<img class="photo" src="../photos/{id_}.{ext}">'
    return keyboard_svg(uid=uid, **B[id_][4])


# ---------------------------------------------------------------- page shell
CSS = f"""
@font-face {{ font-family: Display; font-weight: 900;
  src: local('Druk Wide Bold'), local('DrukWide-Bold'), local('Druk Wide Super'),
       url(../fonts/DrukWide-Bold.woff2), url(../fonts/DrukWide-Bold.otf),
       url(../fonts/archivo-wide-900.woff2) format('woff2'); }}
@font-face {{ font-family: Body; font-weight: 800; src: url(../fonts/archivo-wide-800.woff2) format('woff2'); }}
@font-face {{ font-family: Body; font-weight: 600; src: url(../fonts/archivo-wide-600.woff2) format('woff2'); }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: {W}px; height: {H}px; background: {BG}; overflow: hidden; }}
body {{ font-family: Body, sans-serif; color: #fff; position: relative; }}
.wrap {{ position: absolute; left: 72px; right: 72px; top: 0; bottom: 0;
  display: flex; flex-direction: column; justify-content: center; padding-bottom: 120px; }}
.pills {{ display: flex; gap: 16px; align-items: center; margin-bottom: 34px; }}
.pill {{ background: {ORANGE}; color: {INK}; font-weight: 800; font-size: 30px; letter-spacing: .14em;
  padding: 16px 32px 14px; border-radius: 999px; text-transform: uppercase; }}
.pill.ghost {{ background: transparent; color: #fff; box-shadow: inset 0 0 0 3px rgba(255,255,255,.28); }}
.h {{ font-family: Display, sans-serif; font-weight: 900; line-height: .86; text-transform: uppercase;
  white-space: nowrap; letter-spacing: -.01em; }}
.o {{ color: {ORANGE}; }}
.sub {{ font-weight: 600; font-size: 34px; color: rgba(255,255,255,.72); margin: 30px 0 42px; }}
.cards {{ display: flex; flex-direction: column; gap: 22px; }}
.card {{ background: #fff; border-radius: 34px; color: {INK}; display: flex; align-items: center;
  padding: 26px 30px 26px 26px; gap: 22px; height: 290px; position: relative; }}
.card .kb {{ flex: 0 0 470px; height: 100%; display: flex; align-items: center; justify-content: center; }}
.card .kb svg, .card .kb img {{ max-width: 100%; max-height: 100%; }}
.card .info {{ flex: 1; display: flex; flex-direction: column; gap: 16px; min-width: 0; }}
.tag {{ align-self: flex-start; background: {ORANGE}; color: {INK}; font-family: Display, sans-serif; font-weight: 900;
  font-size: 26px; padding: 10px 20px 8px; border-radius: 999px; white-space: nowrap; text-transform: uppercase; max-width: 100%; overflow: hidden; }}
.verdict {{ font-weight: 600; font-size: 25px; line-height: 1.28; color: #4a4a50; }}
.mark {{ display: flex; align-items: center; gap: 12px; height: 46px; }}
.logo-ico svg {{ height: 40px; width: 40px; display: block; }}
.mark-name {{ font-family: Display, sans-serif; font-weight: 900; font-size: 30px; text-transform: uppercase; white-space: nowrap; }}
.wordmark {{ font-family: Display, sans-serif; font-weight: 900; font-size: 34px; white-space: nowrap; }}
.mark.sm {{ height: 44px; gap: 10px; }}
.mark.sm .logo-ico svg {{ height: 36px; width: 36px; }}
.mark.sm .mark-name, .mark.sm .wordmark {{ font-size: 28px; }}
.s .card {{ height: 380px; }}
.s .card .kb {{ flex-basis: 500px; }}
.s .tag {{ font-size: 30px; }}
.s .verdict {{ font-size: 28px; }}
.crown {{ position: absolute; top: -18px; right: 26px; background: {INK}; color: {ORANGE};
  font-family: Display; font-weight: 900; font-size: 24px; padding: 10px 18px 8px; border-radius: 999px;
  box-shadow: 0 0 0 4px {ORANGE}; }}
.swipe {{ position: absolute; left: 72px; bottom: 230px; font-weight: 800; font-size: 26px;
  letter-spacing: .14em; color: rgba(255,255,255,.55); }}
.photo {{ object-fit: contain; }}
/* cover */
.duo {{ display: flex; gap: 26px; margin-top: 48px; }}
.duo .card {{ flex: 1; flex-direction: column; height: 330px; padding: 26px; justify-content: center; }}
.duo .card .kb {{ flex: 1; width: 100%; }}
.duo .tag {{ position: absolute; left: 20px; bottom: 20px; font-size: 32px; padding: 12px 24px 10px; }}
/* final */
.rows {{ display: flex; flex-direction: column; gap: 14px; margin-top: 40px; }}
.row {{ display: flex; gap: 14px; height: 150px; }}
.lbl {{ flex: 0 0 150px; border-radius: 26px; display: flex; align-items: center; justify-content: center;
  font-family: Display; font-weight: 900; font-size: 74px; color: {INK}; }}
.lbl.trash {{ font-size: 28px; }}
.chips {{ flex: 1; background: #fff; border-radius: 26px; display: flex; flex-wrap: wrap; align-content: center;
  gap: 14px 34px; padding: 18px 30px; color: {INK}; }}
"""

FIT_JS = """
<script>
document.fonts.ready.then(() => {
  const box = document.querySelector('.wrap').clientWidth;
  document.querySelectorAll('[data-fit]').forEach(el => {
    const max = +el.dataset.fit; let s = max; el.style.fontSize = s + 'px';
    while (el.scrollWidth > box && s > 20) { s -= 2; el.style.fontSize = s + 'px'; }
  });
  document.body.dataset.ready = '1';
});
</script>"""


def page(body, cls=""):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body class="{cls}"><div class="wrap">{body}</div>{FIT_JS}</body></html>')


def card(id_, uid, crown=None):
    name, word, model, verdict, _ = B[id_]
    c = f'<div class="crown">{crown}</div>' if crown else ""
    return (f'<div class="card">{c}<div class="kb">{visual(id_, uid)}</div><div class="info">'
            f'{brand_mark(id_)}<div class="tag">{html.escape(model)}</div>'
            f'<div class="verdict">{html.escape(verdict)}</div></div></div>')


def cover():
    left = keyboard_svg(lay="full", case="#d9dade", cap="#fbfbfd", mod="#f1f1f4", accent=None, low=True, uid="c1")
    right = keyboard_svg(uid="c2", **B["wooting"][4])
    body = f"""
    <div class="pills"><div class="pill">Keyboard Tier List</div><div class="pill ghost">2026</div></div>
    <div class="h" data-fit="230">KEYBOARD</div>
    <div class="h o" data-fit="150" style="margin:22px 0 20px">BRANDS</div>
    <div class="h" data-fit="230">RANKED</div>
    <div class="duo">
      <div class="card"><div class="kb">{left}</div><div class="tag">Trash?</div></div>
      <div class="card"><div class="kb">{right}</div><div class="tag">S tier?</div></div>
    </div>
    <div class="sub" style="margin:36px 0 0">14 brands. Worst to best. Swipe &rarr;</div>"""
    return page(body)


def tier_slide(i, key, label, sub, ids):
    head = (f'<div class="h" data-fit="250">TRASH</div><div class="h o" data-fit="250">TIER</div>'
            if key == "trash" else
            f'<div class="h" data-fit="300">{label} <span class="o">TIER</span></div>')
    crown = (lambda j: "#1" if j == 0 else None) if key == "s" else (lambda j: None)
    cards = "".join(card(x, f"{key}{j}", crown(j)) for j, x in enumerate(ids))
    body = f"""
    <div class="pills"><div class="pill">Keyboard Tier List</div><div class="pill ghost">{i}/5</div></div>
    {head}
    <div class="sub">{html.escape(sub)}</div>
    <div class="cards">{cards}</div>"""
    return page(body, "s" if key == "s" else "")


def final():
    shades = {"s": ORANGE, "a": "#FF8C4A", "b": "#FFB083", "c": "#FFD3B8", "trash": "#8C8C92"}
    rows = ""
    for key, label, _, ids in reversed(TIERS):
        chips = "".join(brand_mark(x, "sm") for x in ids)
        rows += (f'<div class="row"><div class="lbl {key}" style="background:{shades[key]}">{label}</div>'
                 f'<div class="chips">{chips}</div></div>')
    body = f"""
    <div class="pills"><div class="pill">Final Ranking</div></div>
    <div class="h" data-fit="250">AGREE<span class="o">?</span></div>
    <div class="rows">{rows}</div>
    <div class="sub" style="margin:40px 0 0">Drop your board in the comments.</div>"""
    return page(body)


def main():
    out = os.path.join(ROOT, "slides")
    os.makedirs(out, exist_ok=True)
    files = {"01-cover.html": cover()}
    for i, (key, label, sub, ids) in enumerate(TIERS, 1):
        files[f"{i + 1:02d}-{key}-tier.html"] = tier_slide(i, key, label, sub, ids)
    files["07-final.html"] = final()
    for n, s in files.items():
        open(os.path.join(out, n), "w").write(s)
    print("\n".join(files))


if __name__ == "__main__":
    main()
