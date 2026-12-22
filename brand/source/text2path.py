"""Shape text with HarfBuzz (kerning included) and return SVG path data.

    from text2path import text_path
    d, width = text_path("bricolage.woff2", "Flynn’s", size=100, axes={"wght": 800, "opsz": 96}, tracking=-0.03)

Coordinates: baseline at y=0, x from 0, y down (SVG).
"""
import io
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

_cache = {}


def _load(path, axes):
    key = (path, tuple(sorted((axes or {}).items())))
    if key in _cache:
        return _cache[key]
    font = TTFont(path)
    if "fvar" in font and axes:
        font = instantiateVariableFont(font, axes)
    buf = io.BytesIO()
    font.flavor = None
    font.save(buf)
    data = buf.getvalue()
    hbfont = hb.Font(hb.Face(data))
    tt = TTFont(io.BytesIO(data))
    _cache[key] = (tt, hbfont)
    return _cache[key]


def text_path(path, text, size, axes=None, tracking=0.0, features=None):
    tt, hbfont = _load(path, axes)
    upem = tt["head"].unitsPerEm
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(hbfont, buf, features or {"kern": True, "liga": True})
    gs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    scale = size / upem
    pen = SVGPathPen(gs)
    x = 0.0
    n = len(buf.glyph_infos)
    for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        name = order[info.codepoint]
        t = TransformPen(pen, (scale, 0, 0, -scale, (x + pos.x_offset) * scale, -pos.y_offset * scale))
        gs[name].draw(t)
        x += pos.x_advance
        if i < n - 1:
            x += tracking * upem
    return pen.getCommands(), x * scale


def metrics(path, size, axes=None):
    tt, _ = _load(path, axes)
    upem = tt["head"].unitsPerEm
    os2 = tt["OS/2"]
    return {"cap": getattr(os2, "sCapHeight", 0) * size / upem, "x": getattr(os2, "sxHeight", 0) * size / upem}
