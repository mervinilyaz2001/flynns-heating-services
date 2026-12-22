"""Builds the Flynn's logo kit as outlined SVGs (no fonts needed to display them).

    pip install fonttools brotli uharfbuzz
    python3 brand/source/build_logo.py            # writes brand/svg/

To change the line under the name (for example to HEATING SERVICES), edit DESC
below and run it again. Export PNGs from the SVGs with any browser or Inkscape.

Mark: a flame cut by a wave. Fire above the wave, water below it: heating
and plumbing in one shape, coloured on the site's thermal scale.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from text2path import text_path, metrics

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "..", "assets", "fonts") + os.sep
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "svg")
os.makedirs(OUT, exist_ok=True)

INK, PAPER, NIGHT, BADGE = "#16121F", "#F7F2EB", "#120D22", "#1A1430"
MUTED_L, MUTED_D = "#5B536A", "#B8AFCB"
NAME, DESC = "Flynn\u2019s", "HEATING & PLUMBING"

# Flame drawn in a 40-unit box (the site's flame), placed into a 100-unit mark.
FLAME = ("M20 33c5.4 0 9.2-3.6 9.2-8.6 0-4.1-2.6-7.1-4.5-9.1-.4 2.1-1.5 3.7-3 4.5C21.8 15.3 19.8 10.7 15.8 7.4"
         "c.4 4-1.7 6.8-3.7 9.3-1.6 2.2-1.6 4.1-1.6 7.6 0 5.1 4 8.7 9.5 8.7z")
S, TX, TY = 3.42, 50 - 19.85 * 3.42, 6 - 7.4 * 3.42          # flame spans y 6 .. ~94
FLAME_T = f"translate({TX:.3f} {TY:.3f}) scale({S})"
WAVE_Y, WAVE_W = 61.5, 6.6


def wave_d():
    x0, x1, amp = 10.0, 90.0, 5.2
    seg = (x1 - x0) / 4
    d = f"M{x0} {WAVE_Y}"
    for k in range(4):
        d += f" q{seg / 2:.2f} {(-amp if k % 2 == 0 else amp):.2f} {seg:.2f} 0"
    return d


STOPS = {
    # on light backgrounds the tip starts at amber so it holds against paper
    "light": [(0, "#FFB547"), (.3, "#F47A2C"), (.52, "#E2453F"), (.6, "#C8285F"), (.64, "#7A3CD6"), (1, "#3D2BA6")],
    # on dark backgrounds the tip glows white-hot
    "dark": [(0, "#FFF4C2"), (.2, "#FFC15A"), (.42, "#F47A2C"), (.6, "#D63A5A"), (.64, "#8A5BFF"), (1, "#4B3BD0")],
}


def mark(uid, variant="light", solid=None):
    """Inner SVG for the mark in a 0..100 box. solid = a single colour (mono versions)."""
    g = ""
    fill = solid
    if not solid:
        stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in STOPS[variant])
        g = f'<linearGradient id="{uid}-g" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient>'
        fill = f"url(#{uid}-g)"
    m = (f'<mask id="{uid}-m" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100">'
         f'<rect width="100" height="100" fill="#fff"/>'
         f'<path d="{wave_d()}" fill="none" stroke="#000" stroke-width="{WAVE_W}" stroke-linecap="round"/></mask>')
    return f'<defs>{g}{m}</defs><g mask="url(#{uid}-m)"><path d="{FLAME}" transform="{FLAME_T}" fill="{fill}"/></g>'


def svg(w, h, inner, title, vb=None):
    vb = vb or f"0 0 {w:.2f} {h:.2f}"
    title = title.replace("&", "&amp;")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{inner}</svg>\n')


# ---- Type ----------------------------------------------------------------------
WM_SIZE = 100
wm_d, wm_w = text_path(FONTS + "bricolage.woff2", NAME, WM_SIZE, {"wght": 800, "opsz": 96}, tracking=-0.02)
cap = metrics(FONTS + "bricolage.woff2", WM_SIZE, {"wght": 800, "opsz": 96})["cap"]
DS = 19.5
d0, w0 = text_path(FONTS + "martian-mono.woff2", DESC, DS, {"wght": 600}, tracking=0)
target = wm_w - 4
tr = (target - w0) / ((len(DESC) - 1) * DS)
ds_d, ds_w = text_path(FONTS + "martian-mono.woff2", DESC, DS, {"wght": 600}, tracking=tr)
DESC_GAP = 54                      # baseline of name to baseline of descriptor
desc_cap = metrics(FONTS + "martian-mono.woff2", DS, {"wght": 600})["cap"]
block_top, block_bottom = -cap, DESC_GAP          # cap top of F .. descriptor baseline
block_h = block_bottom - block_top


def text_block(ink, muted):
    return (f'<path d="{wm_d}" fill="{ink}"/>'
            f'<path d="{ds_d}" fill="{muted}" transform="translate(3 {DESC_GAP})"/>')


# ---- Horizontal lockup ---------------------------------------------------------------
def horizontal(variant, ink, muted, solid=None, uid="h"):
    mh = block_h * 1.26                 # flame a touch taller than the text block, centred on it
    scale = mh / 100
    gap = 26
    pad = 4
    mx, my = pad - mh * 0.18, pad       # the flame fills x 18..82 of its 100-unit box
    tx = pad + mh * 0.64 + gap
    ty = pad + (mh - block_h) / 2 + cap
    W = tx + max(wm_w, ds_w + 3) + pad
    H = mh + pad * 2
    inner = (f'<g transform="translate({mx:.2f} {my:.2f}) scale({scale:.4f})">{mark(uid, variant, solid)}</g>'
             f'<g transform="translate({tx:.2f} {ty:.2f})">{text_block(ink, muted)}</g>')
    return W, H, inner


# ---- Stacked lockup -----------------------------------------------------------------
def stacked(variant, ink, muted, solid=None, uid="s"):
    tw = max(wm_w, ds_w + 3)
    mh = 150
    pad = 4
    W = tw + pad * 2
    mx = (W - mh) / 2
    gap = 22
    ty = pad + mh + gap + cap
    H = ty + DESC_GAP + 4 + pad
    inner = (f'<g transform="translate({mx:.2f} {pad}) scale({mh / 100:.4f})">{mark(uid, variant, solid)}</g>'
             f'<g transform="translate({pad + (tw - wm_w) / 2:.2f} {ty:.2f})">{text_block(ink, muted)}</g>')
    return W, H, inner


def write(name, w, h, inner, title):
    open(os.path.join(OUT, name), "w").write(svg(w, h, inner, title))
    return name


files = []
T = "Flynn's Heating & Plumbing"
files.append(write("flynns-mark.svg", 100, 100, mark("mk", "light"), "Flynn's mark"))
files.append(write("flynns-mark-on-dark.svg", 100, 100, mark("mkd", "dark"), "Flynn's mark"))
files.append(write("flynns-mark-black.svg", 100, 100, mark("mkb", solid=INK), "Flynn's mark"))
files.append(write("flynns-mark-white.svg", 100, 100, mark("mkw", solid="#FFFFFF"), "Flynn's mark"))
# App icon / favicon: flame on the night badge, sized for small screens
icon_inner = (f'<rect width="100" height="100" rx="23" fill="{BADGE}"/>'
              f'<g transform="translate(13 13) scale(.74)">{mark("ic", "dark")}</g>')
files.append(write("flynns-icon.svg", 100, 100, icon_inner, "Flynn's"))
icon_sq = (f'<rect width="100" height="100" fill="{BADGE}"/>'
           f'<g transform="translate(15 15) scale(.70)">{mark("isq", "dark")}</g>')
files.append(write("flynns-icon-square.svg", 100, 100, icon_sq, "Flynn's"))

for fn, args in [("flynns-logo.svg", ("light", INK, MUTED_L, None)),
                 ("flynns-logo-white.svg", ("dark", "#FFFFFF", MUTED_D, None)),
                 ("flynns-logo-black.svg", ("light", INK, INK, INK)),
                 ("flynns-logo-mono-white.svg", ("dark", "#FFFFFF", "#FFFFFF", "#FFFFFF"))]:
    w, h, inner = horizontal(*args, uid=fn.split(".")[0])
    files.append(write(fn, w, h, inner, T))
for fn, args in [("flynns-logo-stacked.svg", ("light", INK, MUTED_L, None)),
                 ("flynns-logo-stacked-white.svg", ("dark", "#FFFFFF", MUTED_D, None))]:
    w, h, inner = stacked(*args, uid=fn.split(".")[0])
    files.append(write(fn, w, h, inner, T))

print("tracking", round(tr, 4), "wordmark", round(wm_w, 1), "desc", round(ds_w, 1), "cap", round(cap, 1))
print("\n".join(files))
