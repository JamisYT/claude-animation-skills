#!/usr/bin/env python3
"""Rate-my-setup slideshow cards, same look as the keyboard tier list.

Run:  python3 build.py && node render.js   ->  out/01-cover.png, 02-ill-go-first.png, 03-your-turn.png
Post order: 01 cover, 02 "I'll go first", then your own setup photos, then 03 as the last slide.
Edit the text in the SLIDES section below, then re-run.
"""
import os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "..", "keyboard-tier-list"))
from build import CSS, FIT_JS, ORANGE, INK  # shared look: colours, fonts, pills, cards

EXTRA = f"""
.wrap {{ right: 110px; }}  /* keep clear of TikTok's like/comment buttons */
.scene {{ background: #fff; border-radius: 34px; height: 470px; margin-top: 46px; position: relative;
  display: flex; align-items: flex-end; justify-content: center; overflow: hidden; }}
.scene svg {{ width: 100%; height: 100%; display: block; }}
.score {{ position: absolute; left: 24px; bottom: 24px; background: {ORANGE}; color: {INK};
  font-family: Display; font-weight: 900; font-size: 54px; padding: 14px 30px 10px; border-radius: 999px; }}
.score small {{ font-size: 30px; }}
.crit {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 46px; }}
.crit div {{ background: #fff; color: {INK}; border-radius: 26px; height: 150px; padding: 24px 26px;
  display: flex; flex-direction: column; justify-content: space-between; }}
.crit b {{ font-family: Display; font-weight: 900; font-size: 30px; text-transform: uppercase; }}
.crit span {{ align-self: flex-start; background: {ORANGE}; font-family: Display; font-weight: 900;
  font-size: 30px; padding: 8px 18px 6px; border-radius: 999px; }}
.arrow {{ font-family: Display; font-weight: 900; font-size: 34px; color: {ORANGE}; margin-top: 40px;
  letter-spacing: .06em; }}
"""


def desk_svg():
    """A simple battlestation line drawing: ultrawide, lamp, speakers, keyboard, mouse, plant."""
    i, o = INK, ORANGE
    return f"""<svg viewBox="0 0 800 400" xmlns="http://www.w3.org/2000/svg">
  <defs><linearGradient id="scr" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#2b2b30"/><stop offset=".55" stop-color="#3a2a22"/><stop offset="1" stop-color="{o}"/></linearGradient>
    <filter id="bl"><feGaussianBlur stdDeviation="22"/></filter></defs>
  <ellipse cx="400" cy="250" rx="300" ry="70" fill="{o}" opacity=".35" filter="url(#bl)"/>
  <rect x="0" y="318" width="800" height="82" fill="#ececef"/>
  <rect x="0" y="312" width="800" height="10" rx="3" fill="#d6d6da"/>
  <!-- monitor -->
  <path d="M175 70 Q400 52 625 70 L625 250 Q400 236 175 250 Z" fill="{i}"/>
  <path d="M187 82 Q400 66 613 82 L613 238 Q400 225 187 238 Z" fill="url(#scr)"/>
  <rect x="385" y="244" width="30" height="50" fill="{i}"/>
  <rect x="345" y="292" width="110" height="14" rx="7" fill="{i}"/>
  <!-- speakers -->
  <rect x="110" y="200" width="48" height="104" rx="10" fill="{i}"/>
  <circle cx="134" cy="232" r="11" fill="#3a3a40"/><circle cx="134" cy="274" r="17" fill="#3a3a40"/>
  <rect x="642" y="200" width="48" height="104" rx="10" fill="{i}"/>
  <circle cx="666" cy="232" r="11" fill="#3a3a40"/><circle cx="666" cy="274" r="17" fill="#3a3a40"/>
  <!-- lamp -->
  <path d="M60 306 L60 150 L98 118" stroke="{i}" stroke-width="9" fill="none" stroke-linecap="round"/>
  <path d="M84 104 L128 128 L104 150 Z" fill="{i}"/>
  <ellipse cx="44" cy="308" rx="32" ry="7" fill="{i}"/>
  <!-- plant -->
  <path d="M742 300 L736 262 L776 262 L770 300 Z" fill="{o}"/>
  <path d="M756 262 Q735 220 718 214 M756 262 Q762 214 786 200 M756 262 Q752 228 758 196" stroke="#2f7d4a"
        stroke-width="8" fill="none" stroke-linecap="round"/>
  <!-- mat, keyboard, mouse -->
  <rect x="215" y="326" width="420" height="58" rx="12" fill="{i}"/>
  <rect x="245" y="334" width="250" height="38" rx="8" fill="#3a3a40"/>
  {''.join(f'<rect x="{252 + c * 20}" y="{340 + r * 10}" width="16" height="7" rx="2" fill="#5a5a62"/>' for r in range(3) for c in range(12))}
  <rect x="252" y="340" width="16" height="7" rx="2" fill="{o}"/>
  <ellipse cx="572" cy="355" rx="20" ry="27" fill="#3a3a40"/>
</svg>"""


def page(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{EXTRA}</style></head>'
            f'<body><div class="wrap">{body}</div>{FIT_JS}</body></html>')


# ---------------------------------------------------------------- SLIDES
SLIDES = {
    "01-cover.html": f"""
    <div class="pills"><div class="pill">Setup Ratings</div><div class="pill ghost">Ep. 01</div></div>
    <div class="h" data-fit="240">RATING</div>
    <div class="h o" data-fit="240" style="margin:18px 0">YOUR</div>
    <div class="h" data-fit="240">SETUPS</div>
    <div class="scene">{desk_svg()}<div class="score">?<small>/10</small></div></div>
    <div class="sub" style="margin:36px 0 0">No mercy. Swipe &rarr;</div>""",

    "02-ill-go-first.html": """
    <div class="pills"><div class="pill">Setup Ratings</div><div class="pill ghost">Ep. 01</div></div>
    <div class="h" data-fit="260">I&rsquo;LL GO</div>
    <div class="h o" data-fit="260" style="margin-top:18px">FIRST</div>
    <div class="sub" style="margin:34px 0 0">My setup. Rate it honestly.</div>
    <div class="crit">
      <div><b>Aesthetic</b><span>?/10</span></div>
      <div><b>Cables</b><span>?/10</span></div>
      <div><b>Peripherals</b><span>?/10</span></div>
      <div><b>Vibes</b><span>?/10</span></div>
    </div>
    <div class="arrow">SWIPE &rarr;</div>""",

    "03-your-turn.html": """
    <div class="pills"><div class="pill">Setup Ratings</div><div class="pill ghost">Ep. 01</div></div>
    <div class="h" data-fit="260">YOUR</div>
    <div class="h o" data-fit="260" style="margin-top:18px">TURN</div>
    <div class="sub" style="margin:34px 0 0">Rate mine out of 10 in the comments.<br>
      Comment &ldquo;RATE MINE&rdquo; and your setup could be in Ep. 02.</div>""",
}


def main():
    out = os.path.join(ROOT, "slides")
    os.makedirs(out, exist_ok=True)
    for n, body in SLIDES.items():
        open(os.path.join(out, n), "w").write(page(body))
        print(n)


if __name__ == "__main__":
    main()
