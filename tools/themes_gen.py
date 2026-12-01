"""Generate full theme token blocks (light + dark) from a few anchors, interpolating in OKLab.

Anchors come from the skills the user invoked:
- neutral ramps: unslop tokens.md (graphite / warm / ink) + design-taste palette families (Forest, Cobalt)
- semantic up/down: unslop toned semantics
- ramps: impeccable colorize (vary lightness, chroma falls off near the neutral end), WCAG AA checked below
"""
import math
from pathlib import Path


def srgb_to_lin(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lin_to_srgb(c: float) -> float:
    c = max(0.0, min(1.0, c))
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def hex_to_rgb(h: str) -> tuple[float, float, float]:
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(x * 2 for x in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def rgb_to_hex(rgb) -> str:
    return '#' + ''.join(f'{round(max(0, min(1, c)) * 255):02x}' for c in rgb)


def to_oklab(h: str):
    r, g, b = (srgb_to_lin(c) for c in hex_to_rgb(h))
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)


def from_oklab(L, a, b) -> str:
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    bb = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return rgb_to_hex((lin_to_srgb(r), lin_to_srgb(g), lin_to_srgb(bb)))


def mix(c1: str, c2: str, t: float) -> str:
    a, b = to_oklab(c1), to_oklab(c2)
    return from_oklab(*(x + (y - x) * t for x, y in zip(a, b)))


def oklch(L, C, H) -> str:
    return from_oklab(L, C * math.cos(math.radians(H)), C * math.sin(math.radians(H)))


def lum(h: str) -> float:
    r, g, b = (srgb_to_lin(c) for c in hex_to_rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: str, b: str) -> float:
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def rgba(h: str, a: float) -> str:
    r, g, b = (round(c * 255) for c in hex_to_rgb(h))
    return f'rgba({r},{g},{b},{a})'


# anchors: page, card, raised, text1, text2, text3, accent, on_accent, up, down
THEMES = {
    'cobalt': {  # unslop "ink" ramp + cobalt (design-taste: Cobalt family, cool world)
        'light': ['#f5f7fa', '#ffffff', '#eceff4', '#111827', '#4b5565', '#5f687b', '#2952cc', '#ffffff', '#15803d', '#dc2626'],
        'dark': ['#0b0d14', '#11141c', '#1a1e28', '#eef0f5', '#a3a9b8', '#7a8296', '#7d9cf0', '#0b1020', '#4cc38a', '#e5484d']},
    'forest': {  # design-taste "Forest": deep green neutrals + bone + amber highlight
        'light': ['#f6f7f4', '#ffffff', '#eceee8', '#18201b', '#4a5650', '#626d66', '#b45309', '#ffffff', '#15803d', '#dc2626'],
        'dark': ['#0f1411', '#151b17', '#1d2520', '#e9eee9', '#a6b0a9', '#7f8a83', '#f0a650', '#1a1206', '#4cc38a', '#e5484d']},
    'graphite': {  # unslop "graphite" ramp + design-taste "pure monochrome": the highlight is ink itself
        'light': ['#fafafa', '#ffffff', '#f4f4f5', '#171717', '#525252', '#6b6b6b', '#171717', '#ffffff', '#15803d', '#dc2626'],
        'dark': ['#141415', '#19191b', '#232325', '#ededed', '#a1a1a6', '#85858b', '#ededed', '#141415', '#4cc38a', '#e5484d']},
    'plum': {  # source sites' brand (macrodatahub / dulieukinhte) on the unslop "warm" ramp
        'light': ['#f7f4ee', '#fdfbf7', '#efe9df', '#1f1b16', '#5e554a', '#6f665a', '#5d2a64', '#ffffff', '#3f7d2c', '#b4442c'],
        'dark': ['#161513', '#1c1a18', '#262421', '#efe9de', '#aaa398', '#8a847a', '#c79ccd', '#1f1022', '#9ccc7a', '#ef8a72']},
}
SERIES_HUES = [70, 250, 140, 0, 30, 300]  # ochre, slate blue, sage, neutral, clay, lavender (c2..c7)


def build(name: str, mode: str, a: list[str]) -> tuple[str, list[str]]:
    page, card, raised, t1, t2, t3, acc, on_acc, up, down = a
    dark = mode == 'dark'
    t = {
        '--paper': page, '--surface': card, '--surface-2': raised, '--row-hover': mix(card, raised, .5),
        '--ink': t1, '--ink-2': t2, '--ink-3': t3,
        '--line': mix(card, t1, .09), '--line-strong': mix(card, t1, .16), '--grid': mix(card, t1, .055),
        '--past': mix(card, t3, .62), '--mid': mix(card, t3, .38),
        '--accent': acc, '--accent-fill': acc, '--on-accent': on_acc, '--accent-wash': mix(card, acc, .12 if not dark else .16),
        '--clay': down, '--up': up, '--down': down, '--pos': up, '--neg': down,
        '--fill-top': rgba(acc, .16 if dark else .12), '--fill-bottom': rgba(acc, 0),
    }
    for i, k in enumerate((.10, .2, .34, .5), 1):
        t[f'--pos-{i}'] = mix(card, up, k)
        t[f'--neg-{i}'] = mix(card, down, k)
    q0 = mix(card, t3, .14)
    for i, k in enumerate((0, .25, .5, .75, 1)):
        t[f'--q{i}'] = mix(q0, acc, k)
    t['--c1'] = acc
    L = .72 if dark else .58
    for i, h in enumerate(SERIES_HUES, 2):
        t[f'--c{i}'] = oklch(L, .015 if h == 0 else .06, h)
    t['--shadow-card'] = 'none' if dark else '0 1px 2px rgba(0,0,0,.05)'
    checks = [f'{name}/{mode} ink-3 on card {contrast(t3, card):.2f}', f'accent on card {contrast(acc, card):.2f}',
              f'on-accent on accent {contrast(on_acc, acc):.2f}', f'up {contrast(up, card):.2f} down {contrast(down, card):.2f}']
    body = ';'.join(f'{k}:{v}' for k, v in t.items())
    return f':root[data-palette="{name}"][data-theme="{mode}"]{{{body}}}', checks


css, report = [], []
for name, modes in THEMES.items():
    for mode, anchors in modes.items():
        block, checks = build(name, mode, anchors)
        css.append(block)
        report += checks
out = Path(__file__).with_name('themes.css')
out.write_text('\n'.join(css) + '\n')
print('\n'.join(report))
