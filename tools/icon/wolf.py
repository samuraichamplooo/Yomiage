"""Yomiage's launcher icon: a charcoal wolf in round vermilion glasses, reading an open book in front of
a pale moon.
Writes Android vector drawables (foreground + monochrome) and an SVG preview.
Usage: python3 wolf.py <res dir> <preview dir>"""
import sys


FUR = '#4B5466'       # charcoal
FUR_DARK = '#343B49'  # shading on the cheeks and ears
FUR_TIP = '#6C7689'   # lighter tips of the ruff
EAR_IN = '#1E222C'
MASK = '#E9E5DB'      # pale face mask
MOON = '#EBDDBB'
INK = '#1B1E27'
VERMILION = '#E0532F'
AMBER = '#F6B73C'
PAGE = '#F4EDDF'
PAGE_LINE = '#C9BFAD'
COVER = '#B73A22'

# Everything is drawn on a 108 grid and scaled about the middle to sit inside the safe zone.
SCALE, PX, PY = 0.82, 54, 55


def mirror(path_pts):
    return [(108 - x, y) for x, y in path_pts]


def poly(pts):
    return 'M' + 'L'.join(f'{x:g},{y:g}' for x, y in pts) + 'Z'


ear_l = [(31, 45), (34.5, 19.5), (48.5, 34.5)]
ear_in_l = [(34.8, 40.5), (35.9, 26.5), (44.3, 35.6)]
# Head: forehead, ear bases, a spiky ruff down the cheeks, into the muzzle (the book hides the chin).
head_l = [(54, 33), (48.5, 34.8), (46.5, 34.6), (32.5, 41.5), (29.8, 47.5), (24.6, 53.2), (30.2, 54.4),
          (24.2, 59.6), (31, 60), (26.8, 66), (34.6, 65.2), (34.5, 70.5), (41, 70), (46, 74), (54, 77)]
head = head_l + list(reversed(mirror(head_l)))[1:-1]
shade_l = [(32.5, 41.5), (29.8, 47.5), (24.6, 53.2), (30.2, 54.4), (24.2, 59.6), (31, 60), (26.8, 66),
           (34.6, 65.2), (34.5, 70.5), (37.5, 62), (35.5, 51)]
tips_l = [(24.6, 53.2), (28.4, 53.9), (27.2, 52), ] 
mask_l = [(54, 38.8), (52.2, 43.5), (49.6, 47.6), (49, 57.5), (42.6, 64), (44.6, 71.2), (54, 75)]
mask = mask_l + list(reversed(mirror(mask_l)))[1:-1]
# Brows: short angled marks that give a focused look.
brow_l = [(37.2, 43.2), (47.6, 44.6), (47.2, 46.2), (37.6, 45)]

EYE_L, EYE_R, EYE_Y, RIM = 43.5, 64.5, 52.5, 7.4


def circle(cx, cy, r):
    return f'M{cx - r:g},{cy:g}a{r:g},{r:g} 0,1 1,{2 * r:g},0a{r:g},{r:g} 0,1 1,{-2 * r:g},0Z'


def ring(cx, cy, r_out, r_in):
    return circle(cx, cy, r_out) + circle(cx, cy, r_in)


nose = 'M50.2,64.2C52.6,62.9 55.4,62.9 57.8,64.2C57.3,66.9 55.6,68.6 54,68.8C52.4,68.6 50.7,66.9 50.2,64.2Z'
bridge = 'M50.6,51.6C52.4,49.6 55.6,49.6 57.4,51.6L57.4,53.6C55.6,51.9 52.4,51.9 50.6,53.6Z'
temples = poly([(36.3, 50.6), (30, 48.6), (30, 50.6), (36.1, 52.6)]) + poly([(71.7, 50.6), (78, 48.6), (78, 50.6), (71.9, 52.6)])
# Lens glints: thin diagonal shines.
glints = poly([(39.5, 49.6), (42.6, 46.9), (43.6, 47.7), (40.4, 50.5)]) + poly([(60.5, 49.6), (63.6, 46.9), (64.6, 47.7), (61.4, 50.5)])

cover = 'M54,73.2C46.5,69.6 37,69.4 28.5,72.2L28.5,86.4C37,83.6 46.5,83.8 54,87.6C61.5,83.8 71,83.6 79.5,86.4L79.5,72.2C71,69.4 61.5,69.6 54,73.2Z'
page_l = 'M54,71.6C47,67.8 38.5,67.6 31,70.2L31,83.4C38.5,80.9 47,81.1 54,84.8Z'
page_r = 'M54,71.6C61,67.8 69.5,67.6 77,70.2L77,83.4C69.5,80.9 61,81.1 54,84.8Z'


def lines(side):
    out = ''
    for k in range(4):
        y0 = 73.2 + k * 2.6
        if side < 0:
            out += f'M35,{y0 + 0.6:g}C40,{y0 - 1:g} 45,{y0 - 0.8:g} 50.5,{y0 + 1.1:g}L50.5,{y0 + 1.9:g}C45,{y0:g} 40,{y0 - 0.2:g} 35,{y0 + 1.4:g}Z'
        else:
            out += f'M73,{y0 + 0.6:g}C68,{y0 - 1:g} 63,{y0 - 0.8:g} 57.5,{y0 + 1.1:g}L57.5,{y0 + 1.9:g}C63,{y0:g} 68,{y0 - 0.2:g} 73,{y0 + 1.4:g}Z'
    return out


ribbon = poly([(53.1, 84), (54.9, 84), (55.2, 91), (54, 89.6), (52.8, 91)])


def paw(cx):
    # A paw over the top edge of the book, with two toe lines.
    return (f'M{cx - 4.8:g},71.8C{cx - 4.8:g},67.6 {cx + 4.8:g},67.6 {cx + 4.8:g},71.8'
            f'C{cx + 4.8:g},74.4 {cx - 4.8:g},74.4 {cx - 4.8:g},71.8Z')


def toes(cx):
    return poly([(cx - 1.9, 70.4), (cx - 1.4, 70.4), (cx - 1.4, 73), (cx - 1.9, 73)]) + \
           poly([(cx + 1.4, 70.4), (cx + 1.9, 70.4), (cx + 1.9, 73), (cx + 1.4, 73)])


def lid(cx, cy, inner):
    """Upper lid over the eye, lower at the inner corner: calm and focused on the page."""
    lo_in, lo_out = cy - 0.5, cy - 1.7
    a, b = (lo_out, lo_in) if inner > 0 else (lo_in, lo_out)
    return poly([(cx - 3.9, cy - 4.2), (cx + 3.9, cy - 4.2), (cx + 3.9, b), (cx - 3.9, a)])


layers = [
    (circle(54, 47, 28.5), MOON),
    (poly(ear_l) + poly(mirror(ear_l)), FUR_DARK),
    (poly(ear_in_l) + poly(mirror(ear_in_l)), EAR_IN),
    (poly(head), FUR),
    (poly(shade_l) + poly(mirror(shade_l)), FUR_DARK),
    (poly(mask), MASK),
    (poly(brow_l) + poly(mirror(brow_l)), FUR_DARK),
    (circle(EYE_L, EYE_Y, 3.2) + circle(EYE_R, EYE_Y, 3.2), AMBER),
    (circle(EYE_L + 0.3, EYE_Y + 1.0, 1.55) + circle(EYE_R - 0.3, EYE_Y + 1.0, 1.55), INK),
    (lid(EYE_L, EYE_Y, 1) + lid(EYE_R, EYE_Y, -1), FUR),
    (circle(EYE_L - 1.1, EYE_Y + 0.2, 0.55) + circle(EYE_R - 1.1, EYE_Y + 0.2, 0.55), '#FFFFFF'),
    (glints, '#FFFFFF73'),
    (ring(EYE_L, EYE_Y, RIM + 1.35, RIM) + ring(EYE_R, EYE_Y, RIM + 1.35, RIM) + bridge + temples, VERMILION),
    (nose, INK),
    (cover, COVER),
    (page_l + page_r, PAGE),
    (lines(-1) + lines(1), PAGE_LINE),
    ('M53.6,71.6L54.4,71.6L54.4,84.8L53.6,84.8Z', PAGE_LINE),
    (ribbon, VERMILION),
    (paw(37.5) + paw(70.5), FUR),
    (toes(37.5) + toes(70.5), FUR_TIP),
]


def android_color(c):
    c = c.lstrip('#')
    if len(c) == 8:  # RRGGBBAA -> AARRGGBB
        c = c[6:] + c[:6]
    else:
        c = 'FF' + c
    return '#' + c.upper()


def vector(paths, header):
    body = '\n'.join(
        f'        <path android:fillColor="{android_color(c)}"{" android:fillType=\"evenOdd\"" if "a" in d else ""}\n'
        f'            android:pathData="{d}" />'
        for d, c in paths)
    return f'''<?xml version="1.0" encoding="utf-8"?>
<!-- {header} Generated by tools/icon/wolf.py. -->
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <group android:pivotX="{PX}" android:pivotY="{PY}" android:scaleX="{SCALE}" android:scaleY="{SCALE}">
{body}
    </group>
</vector>
'''


def main(RES, PREVIEW):
    open(f'{RES}/drawable/ic_wolf_fg.xml', 'w').write(
        vector(layers, 'A charcoal wolf in round vermilion glasses, reading an open book in front of a pale moon.'))

    # Monochrome (themed icons): one colour, details as holes.
    mono_head = poly(head) + poly(ear_l) + poly(mirror(ear_l))
    mono = [
        (poly(ear_l) + poly(mirror(ear_l)), '#FFFFFF'),
        (poly(head) + circle(EYE_L, EYE_Y, RIM) + circle(EYE_R, EYE_Y, RIM) + nose, '#FFFFFF'),
        (circle(EYE_L, EYE_Y, 2.6) + circle(EYE_R, EYE_Y, 2.6), '#FFFFFF'),
        (cover, '#FFFFFF'),
    ]
    open(f'{RES}/drawable/ic_wolf_mono.xml', 'w').write(vector(mono, 'Themed-icon silhouette.'))

    # Preview: background like ic_launcher_bg, then the foreground, at full size and in a circle mask.
    def svg_paths(paths):
        out = []
        for d, c in paths:
            fill = c[:7]
            op = f' fill-opacity="{int(c[7:], 16) / 255:.2f}"' if len(c) == 9 else ''
            rule = ' fill-rule="evenodd"' if 'a' in d else ''
            out.append(f'<path d="{d}" fill="{fill}"{op}{rule}/>')
        return '\n'.join(out)

    g = f'<g transform="translate({PX} {PY}) scale({SCALE}) translate({-PX} {-PY})">{svg_paths(layers)}</g>'
    gm = f'<g transform="translate({PX} {PY}) scale({SCALE}) translate({-PX} {-PY})">{svg_paths(mono)}</g>'
    bg = '''<defs><radialGradient id="bg" cx="54" cy="48" r="76" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#272B38"/><stop offset="1" stop-color="#0C0D12"/></radialGradient>
    <clipPath id="c"><circle cx="54" cy="54" r="36"/></clipPath>
    <clipPath id="s"><rect x="9" y="9" width="90" height="90" rx="26"/></clipPath></defs>'''
    open(f'{PREVIEW}/wolf.svg', 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 108" width="990" height="324">{bg}'
        f'<g clip-path="url(#s)"><rect width="108" height="108" fill="url(#bg)"/>{g}</g>'
        f'<g transform="translate(111 0)"><g clip-path="url(#c)"><rect width="108" height="108" fill="url(#bg)"/>{g}</g></g>'
        f'<g transform="translate(222 0)"><g clip-path="url(#c)"><rect width="108" height="108" fill="#3B4A5C"/>'
        f'<g fill="#D7E3F4">{gm.replace("#FFFFFF", "#D7E3F4")}</g></g></g></svg>')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
