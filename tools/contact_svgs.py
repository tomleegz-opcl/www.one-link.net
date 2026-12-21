# -*- coding: utf-8 -*-
"""Original contact-page SVG illustrations. Palette matches network service art."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "contact")

NAVY = "#0a1a33"
NAVY2 = "#143056"
BLUE = "#0d8bd9"
BLUE2 = "#3aa6e6"
BLUE_D = "#0a6eae"
TINT = "#e8f4fc"
LINE = "#b7d4ea"
SOFT = "#7eb6d9"
FONT = "Inter, Noto Sans SC, PingFang SC, Microsoft YaHei, sans-serif"


def defs(uid):
    return f'''<defs>
<linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#f7fbfe"/><stop offset="1" stop-color="#e4f1fa"/>
</linearGradient>
<linearGradient id="nv{uid}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{NAVY2}"/><stop offset="1" stop-color="{NAVY}"/>
</linearGradient>
<linearGradient id="bl{uid}" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{BLUE2}"/><stop offset="1" stop-color="{BLUE}"/>
</linearGradient>
<linearGradient id="gl{uid}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#eef6fc"/>
</linearGradient>
<linearGradient id="sky{uid}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#d7eefb"/><stop offset="1" stop-color="#eef6fc"/>
</linearGradient>
<pattern id="dt{uid}" width="28" height="28" patternUnits="userSpaceOnUse">
<circle cx="8" cy="8" r="1.1" fill="{BLUE}" opacity=".10"/>
</pattern>
</defs>'''


def frame(uid, w, h, rx=24):
    return (
        f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#bg{uid})"/>'
        f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#dt{uid})"/>'
        f'<rect x="1.2" y="1.2" width="{w-2.4}" height="{h-2.4}" rx="{rx-1}" fill="none" stroke="{LINE}" stroke-width="1.6"/>'
    )


def svg(uid, w, h, body, rx=24):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-hidden="true">'
        f"{defs(uid)}{frame(uid, w, h, rx)}{body}</svg>"
    )


def windows(x, y, cols, rows, cw, ch, gx, gy, fill=TINT):
    parts = []
    for r in range(rows):
        for c in range(cols):
            parts.append(
                f'<rect x="{x + c * (cw + gx):.1f}" y="{y + r * (ch + gy):.1f}" width="{cw}" height="{ch}" rx="1.4" fill="{fill}"/>'
            )
    return "".join(parts)


def hero():
    uid = "ch"
    body = []
    # globe
    body.append(f'<circle cx="392" cy="198" r="96" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="2.4"/>')
    body.append(f'<ellipse cx="392" cy="198" rx="96" ry="36" fill="none" stroke="{SOFT}" stroke-width="1.8" opacity=".85"/>')
    body.append(f'<ellipse cx="392" cy="198" rx="52" ry="96" fill="none" stroke="{SOFT}" stroke-width="1.8" opacity=".85"/>')
    body.append(f'<path d="M296 198 H488" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    body.append(f'<path d="M318 148 C 350 168, 434 168, 466 148" fill="none" stroke="{BLUE2}" stroke-width="1.8"/>')
    body.append(f'<path d="M318 248 C 350 228, 434 228, 466 248" fill="none" stroke="{BLUE2}" stroke-width="1.8"/>')
    body.append(f'<circle cx="392" cy="198" r="96" fill="none" stroke="{BLUE}" stroke-width="2.2" opacity=".35"/>')
    # land masses (abstract)
    body.append(f'<path d="M348 168 C 360 154, 386 150, 404 162 C 418 172, 414 190, 398 196 C 380 204, 356 196, 348 180 Z" fill="{BLUE}" opacity=".55"/>')
    body.append(f'<path d="M412 214 C 428 206, 452 214, 456 230 C 448 244, 424 246, 412 234 Z" fill="{BLUE2}" opacity=".5"/>')
    # orbit nodes
    nodes = [(292, 118), (492, 128), (508, 248), (286, 268), (392, 86)]
    for x, y in nodes:
        body.append(f'<circle cx="{x}" cy="{y}" r="8" fill="#ffffff" stroke="{BLUE}" stroke-width="2.2"/>')
        body.append(f'<circle cx="{x}" cy="{y}" r="3" fill="{BLUE}"/>')
    body.append(f'<path d="M292 118 C 330 96, 360 92, 392 86" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
    body.append(f'<path d="M392 86 C 430 92, 464 108, 492 128" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
    body.append(f'<path d="M492 128 C 512 168, 516 210, 508 248" fill="none" stroke="{SOFT}" stroke-width="2.2" stroke-dasharray="6 5"/>')
    body.append(f'<path d="M286 268 C 310 292, 360 300, 392 294" fill="none" stroke="{BLUE_D}" stroke-width="2.2" stroke-dasharray="2 6"/>')
    # customer-service figure
    body.append(f'<rect x="58" y="248" width="168" height="18" rx="6" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="2"/>')
    body.append(f'<rect x="78" y="266" width="16" height="42" rx="3" fill="{NAVY}"/>')
    body.append(f'<rect x="190" y="266" width="16" height="42" rx="3" fill="{NAVY}"/>')
    body.append(f'<circle cx="142" cy="168" r="28" fill="url(#gl{uid})" stroke="{NAVY}" stroke-width="2.2"/>')
    body.append(f'<path d="M114 164 C 114 138, 170 138, 170 164" fill="none" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/>')
    body.append(f'<rect x="108" y="158" width="12" height="20" rx="4" fill="{BLUE}" stroke="{NAVY}" stroke-width="1.6"/>')
    body.append(f'<rect x="164" y="158" width="12" height="20" rx="4" fill="{BLUE}" stroke="{NAVY}" stroke-width="1.6"/>')
    body.append(f'<path d="M170 176 C 186 176, 190 188, 178 194" fill="none" stroke="{NAVY}" stroke-width="2.4" stroke-linecap="round"/>')
    body.append(f'<circle cx="176" cy="196" r="4" fill="{BLUE}"/>')
    body.append(f'<path d="M108 214 C 112 196, 172 196, 176 214 L 184 248 H 100 Z" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="2.2" stroke-linejoin="round"/>')
    # speech / connection from agent to globe
    body.append(f'<path d="M184 210 C 230 188, 270 186, 300 196" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linecap="round"/>')
    body.append(f'<circle cx="242" cy="190" r="4.5" fill="{BLUE}"/>')
    # phone chip
    body.append(f'<rect x="214" y="292" width="86" height="52" rx="12" fill="#ffffff" stroke="{BLUE}" stroke-width="1.8"/>')
    body.append(f'<path d="M238 308 C 238 304, 244 302, 248 306 L 252 312 C 254 314, 252 318, 248 318 C 250 324, 256 328, 262 328 C 264 324, 268 322, 270 324 L 276 328 C 280 332, 278 338, 274 338 C 256 340, 236 326, 238 308 Z" fill="{BLUE}"/>')
    # mail chip
    body.append(f'<rect x="470" y="292" width="92" height="52" rx="12" fill="#ffffff" stroke="{NAVY}" stroke-width="1.8"/>')
    body.append(f'<rect x="490" y="306" width="52" height="28" rx="4" fill="{TINT}" stroke="{NAVY}" stroke-width="1.6"/>')
    body.append(f'<path d="M490 310 L 516 326 L 542 310" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    return svg(uid, 640, 400, "".join(body))


def icon_phone():
    uid = "ph"
    body = (
        f'<rect x="18" y="18" width="60" height="60" rx="16" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="2"/>'
        f'<path d="M36 34 C 36 30, 42 28, 46 32 L 50 38 C 52 40, 50 44, 46 44 C 48 52, 54 58, 62 58 C 64 54, 68 52, 70 54 L 76 58 C 80 62, 78 68, 74 68 C 54 70, 34 54, 36 34 Z" fill="#ffffff"/>'
        f'<path d="M58 30 C 66 30, 72 36, 72 44" fill="none" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round"/>'
        f'<path d="M58 24 C 70 24, 78 32, 78 44" fill="none" stroke="#d7eefb" stroke-width="2.2" stroke-linecap="round"/>'
    )
    return svg(uid, 96, 96, body, rx=22)


def icon_email():
    uid = "em"
    body = (
        f'<rect x="18" y="18" width="60" height="60" rx="16" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="2"/>'
        f'<rect x="30" y="36" width="36" height="26" rx="4" fill="{TINT}" stroke="#ffffff" stroke-width="1.6"/>'
        f'<path d="M30 40 L 48 54 L 66 40" fill="none" stroke="{BLUE}" stroke-width="2.2" stroke-linejoin="round"/>'
        f'<path d="M30 58 L 42 48 M66 58 L 54 48" fill="none" stroke="{SOFT}" stroke-width="1.6"/>'
    )
    return svg(uid, 96, 96, body, rx=22)


def skyline_base(uid, extra):
    w, h = 640, 200
    parts = [
        f'<rect width="{w}" height="{h}" fill="url(#sky{uid})"/>',
        f'<rect width="{w}" height="{h}" fill="url(#dt{uid})"/>',
        f'<circle cx="86" cy="42" r="16" fill="#ffffff" opacity=".7"/>',
        f'<circle cx="108" cy="42" r="12" fill="#ffffff" opacity=".55"/>',
        extra,
        f'<rect x="0" y="168" width="{w}" height="32" fill="{NAVY}"/>',
        f'<path d="M0 168 H640" stroke="{BLUE}" stroke-width="3"/>',
        f'<rect x="1.2" y="1.2" width="{w-2.4}" height="{h-2.4}" rx="0" fill="none" stroke="{LINE}" stroke-width="1.6"/>',
    ]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-hidden="true">'
        f"{defs(uid)}{''.join(parts)}</svg>"
    )


def shanghai():
    uid = "sh"
    b = []
    # left mid towers
    b.append(f'<rect x="36" y="92" width="46" height="76" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(44, 102, 3, 5, 8, 8, 5, 5))
    b.append(f'<rect x="90" y="74" width="38" height="94" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(97, 84, 2, 6, 8, 8, 6, 5, "#ffffff"))
    # Jin Mao inspired pagoda tower
    b.append(f'<path d="M148 168 V78 L160 70 L172 78 V168 Z" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(f'<rect x="144" y="96" width="32" height="6" fill="{BLUE}"/>')
    b.append(f'<rect x="142" y="118" width="36" height="6" fill="{BLUE}"/>')
    b.append(f'<rect x="140" y="140" width="40" height="6" fill="{BLUE}"/>')
    b.append(f'<path d="M160 70 V52" stroke="{NAVY}" stroke-width="2.4"/>')
    # SWFC inspired trapezoid
    b.append(f'<path d="M196 168 L206 62 H246 L256 168 Z" fill="url(#gl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(f'<rect x="216" y="74" width="20" height="16" rx="2" fill="{TINT}" stroke="{NAVY}" stroke-width="1.4"/>')
    b.append(windows(214, 100, 2, 5, 8, 8, 8, 5, "#9ec9e6"))
    # Shanghai Tower inspired twist
    b.append(f'<path d="M278 168 C 274 120, 286 78, 300 48 C 318 78, 328 122, 322 168 Z" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(f'<path d="M292 60 C 304 88, 308 128, 304 164" fill="none" stroke="#ffffff" stroke-width="2" opacity=".55"/>')
    # Oriental Pearl inspired spheres
    b.append(f'<path d="M372 168 V118" stroke="{NAVY}" stroke-width="6"/>')
    b.append(f'<path d="M372 92 V58" stroke="{NAVY}" stroke-width="5"/>')
    b.append(f'<path d="M372 40 V22" stroke="{NAVY}" stroke-width="3"/>')
    b.append(f'<circle cx="372" cy="108" r="22" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="2"/>')
    b.append(f'<circle cx="372" cy="52" r="14" fill="#ffffff" stroke="{NAVY}" stroke-width="2"/>')
    b.append(f'<circle cx="372" cy="18" r="5" fill="{BLUE}" stroke="{NAVY}" stroke-width="1.6"/>')
    b.append(f'<path d="M350 168 L360 128 H384 L394 168 Z" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.6"/>')
    # right cluster
    b.append(f'<rect x="430" y="86" width="42" height="82" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(438, 96, 3, 5, 8, 8, 4, 5))
    b.append(f'<rect x="482" y="64" width="50" height="104" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(491, 76, 3, 7, 8, 8, 5, 5, "#ffffff"))
    b.append(f'<rect x="544" y="100" width="56" height="68" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(554, 110, 3, 4, 10, 8, 5, 5))
    # river highlight
    b.append(f'<path d="M0 180 C 80 174, 160 186, 240 178 C 340 168, 430 188, 520 176 C 580 170, 620 180, 640 176" fill="none" stroke="{SOFT}" stroke-width="2" opacity=".7"/>')
    return skyline_base(uid, "".join(b))


def shenzhen():
    uid = "sz"
    b = []
    b.append(f'<rect x="28" y="108" width="52" height="60" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(36, 118, 3, 3, 10, 8, 5, 5))
    # civic-centre inspired wide roof
    b.append(f'<path d="M96 168 V118 H214 V168 Z" fill="url(#gl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(f'<path d="M88 118 L155 86 L222 118 Z" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="1.8" stroke-linejoin="round"/>')
    b.append(windows(110, 128, 5, 2, 14, 10, 6, 6, "#9ec9e6"))
    # Diwang inspired
    b.append(f'<rect x="236" y="70" width="40" height="98" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(f'<path d="M256 70 V42" stroke="{NAVY}" stroke-width="2.6"/>')
    b.append(windows(244, 82, 2, 6, 8, 8, 8, 5))
    # KK100 inspired rounded crown
    b.append(f'<path d="M292 168 V78 C 292 58, 340 58, 340 78 V168 Z" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(304, 88, 2, 6, 10, 8, 8, 5, "#ffffff"))
    # Ping An inspired taper
    b.append(f'<path d="M368 168 L378 36 H418 L428 168 Z" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(f'<path d="M398 36 V16" stroke="{NAVY}" stroke-width="2.8"/>')
    b.append(f'<circle cx="398" cy="14" r="3.5" fill="{BLUE}"/>')
    b.append(windows(384, 52, 2, 9, 10, 8, 8, 4))
    # right towers
    b.append(f'<rect x="448" y="88" width="46" height="80" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(456, 98, 3, 5, 8, 8, 5, 5, "#ffffff"))
    b.append(f'<rect x="506" y="72" width="36" height="96" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(513, 84, 2, 6, 8, 8, 6, 5))
    b.append(f'<rect x="554" y="104" width="58" height="64" fill="url(#gl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(564, 114, 3, 3, 10, 8, 6, 6, "#9ec9e6"))
    b.append(f'<path d="M0 180 C 90 174, 180 186, 280 176 C 380 166, 480 186, 640 174" fill="none" stroke="{SOFT}" stroke-width="2" opacity=".7"/>')
    return skyline_base(uid, "".join(b))


def hongkong():
    uid = "hk"
    b = []
    # Victoria Peak inspired ridge
    b.append(f'<path d="M0 168 L0 118 L48 92 L96 112 L150 78 L210 108 L268 86 L330 116 L400 74 L470 108 L530 90 L590 112 L640 98 L640 168 Z" fill="#c5dff0" stroke="{NAVY}" stroke-width="1.4" opacity=".95"/>')
    b.append(f'<path d="M0 168 L0 132 L70 118 L140 128 L220 112 L300 130 L390 114 L480 128 L560 116 L640 126 L640 168 Z" fill="#a9cfe6"/>')
    # ICC-like on left (Kowloon hint)
    b.append(f'<rect x="42" y="78" width="28" height="90" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.6"/>')
    b.append(windows(48, 88, 2, 6, 6, 8, 5, 4))
    # IFC inspired pair
    b.append(f'<rect x="168" y="58" width="32" height="110" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(174, 68, 2, 8, 8, 8, 6, 4, "#ffffff"))
    b.append(f'<rect x="208" y="78" width="28" height="90" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(214, 88, 2, 6, 6, 8, 5, 4))
    # Bank of China inspired triangles
    b.append(f'<path d="M262 168 L262 70 L292 48 L322 70 V168 Z" fill="url(#gl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(f'<path d="M262 70 L292 168 L322 70" fill="none" stroke="{BLUE}" stroke-width="1.8"/>')
    b.append(f'<path d="M262 112 L322 112" fill="none" stroke="{NAVY}" stroke-width="1.4"/>')
    # central cluster
    b.append(f'<rect x="340" y="64" width="36" height="104" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(347, 74, 2, 7, 8, 8, 6, 4))
    b.append(f'<rect x="384" y="50" width="30" height="118" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(390, 60, 2, 9, 7, 7, 5, 4, "#ffffff"))
    b.append(f'<rect x="422" y="84" width="40" height="84" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(430, 94, 2, 5, 10, 8, 6, 5))
    b.append(f'<rect x="476" y="72" width="34" height="96" fill="url(#gl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(483, 82, 2, 6, 8, 8, 6, 5, "#9ec9e6"))
    b.append(f'<rect x="522" y="96" width="48" height="72" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(530, 106, 3, 4, 8, 8, 5, 5, "#ffffff"))
    b.append(f'<rect x="580" y="110" width="36" height="58" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.8"/>')
    b.append(windows(586, 118, 2, 3, 8, 8, 6, 5))
    # harbour
    b.append(f'<path d="M0 180 C 70 172, 150 188, 230 176 C 320 164, 410 188, 500 174 C 560 166, 610 180, 640 174" fill="none" stroke="{SOFT}" stroke-width="2.2" opacity=".8"/>')
    b.append(f'<path d="M40 188 H120" stroke="#ffffff" stroke-width="2" opacity=".35"/>')
    b.append(f'<path d="M200 190 H290" stroke="#ffffff" stroke-width="2" opacity=".35"/>')
    return skyline_base(uid, "".join(b))


def offices_map():
    uid = "mp"
    body = []
    # Original stylised east/south China coast — decorative, not a survey map.
    body.append(
        f'<path d="M92 108 L128 78 L176 72 L214 84 L258 68 L304 62 L348 74 '
        f'L392 58 L438 46 L486 62 L512 86 L498 112 L468 122 L452 138 '
        f'L468 150 L430 146 L456 164 L424 170 L408 186 L416 200 '
        f'L398 214 L392 232 L368 244 L348 252 L322 248 L304 262 '
        f'L276 252 L248 260 L214 248 L186 256 L156 240 L128 246 '
        f'L108 222 L96 194 L78 168 L84 138 Z" '
        f'fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="2.2" stroke-linejoin="round"/>'
    )
    body.append(
        f'<path d="M128 124 L168 100 L214 104 L258 90 L304 88 L340 100 '
        f'L368 118 L360 142 L376 160 L362 184 L368 208 L346 222 '
        f'L318 220 L292 234 L258 226 L226 234 L196 220 L168 226 '
        f'L146 206 L138 178 L120 156 Z" fill="#ffffff" opacity=".16"/>'
    )
    # Hainan
    body.append(
        f'<path d="M286 286 C 296 276, 322 276, 332 288 C 326 302, 296 304, 286 294 Z" '
        f'fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.6"/>'
    )
    # Taiwan
    body.append(
        f'<path d="M468 196 C 480 204, 482 236, 470 256 C 458 244, 456 212, 468 196 Z" '
        f'fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="1.6"/>'
    )
    # Hong Kong island, just off the south coast
    body.append(
        f'<ellipse cx="372" cy="262" rx="12" ry="6" fill="{NAVY}" stroke="#ffffff" stroke-width="1.2"/>'
    )
    # connection arcs: Shanghai → Shenzhen → Hong Kong
    body.append(f'<path d="M408 200 C 386 220, 364 238, 348 252" fill="none" stroke="#ffffff" stroke-width="2.4" stroke-dasharray="6 5"/>')
    body.append(f'<path d="M348 252 C 356 256, 364 260, 372 262" fill="none" stroke="#ffffff" stroke-width="2.4" stroke-dasharray="6 5"/>')
    body.append(f'<path d="M408 200 C 446 222, 430 256, 372 262" fill="none" stroke="{TINT}" stroke-width="2" opacity=".85"/>')

    def pin(x, y):
        return (
            f'<path d="M{x} {y+20} C {x-15} {y+3}, {x-15} {y-15}, {x} {y-15} '
            f'C {x+15} {y-15}, {x+15} {y+3}, {x} {y+20} Z" fill="{NAVY}" stroke="#ffffff" stroke-width="2"/>'
            f'<circle cx="{x}" cy="{y-2}" r="5.5" fill="{BLUE}"/>'
            f'<circle cx="{x}" cy="{y-2}" r="2.2" fill="#ffffff"/>'
        )

    body.append(pin(408, 200))  # Shanghai, Yangtze mouth
    body.append(pin(348, 252))  # Shenzhen, Pearl River east bank
    body.append(pin(372, 262))  # Hong Kong
    body.append(f'<circle cx="92" cy="304" r="26" fill="#ffffff" stroke="{LINE}" stroke-width="1.6"/>')
    body.append(f'<path d="M92 284 L98 304 L92 324 L86 304 Z" fill="{BLUE}"/>')
    body.append(f'<path d="M72 304 L92 298 L112 304 L92 310 Z" fill="{NAVY}"/>')
    body.append(f'<circle cx="92" cy="304" r="3.2" fill="#ffffff" stroke="{NAVY}" stroke-width="1.4"/>')
    body.append(f'<path d="M528 78 C 554 78, 572 96, 572 122" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
    body.append(f'<path d="M528 62 C 566 62, 592 88, 592 122" fill="none" stroke="{SOFT}" stroke-width="2.2"/>')
    body.append(f'<circle cx="528" cy="122" r="7" fill="{NAVY}"/>')
    return svg(uid, 640, 360, "".join(body))


def write(name, content):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(path)


if __name__ == "__main__":
    write("hero-connect.svg", hero())
    write("icon-phone.svg", icon_phone())
    write("icon-email.svg", icon_email())
    write("skyline-shanghai.svg", shanghai())
    write("skyline-shenzhen.svg", shenzhen())
    write("skyline-hongkong.svg", hongkong())
    write("offices-map.svg", offices_map())
