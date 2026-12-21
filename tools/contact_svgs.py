# -*- coding: utf-8 -*-
"""Premium contact-page SVG illustrations. No country maps, no cartoon figures."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "contact")

NAVY = "#0a1a33"
BLUE = "#0d8bd9"
FONT = "Inter, Noto Sans SC, PingFang SC, Microsoft YaHei, sans-serif"


def glow_filter(uid, blur=6):
    return f'''<filter id="gw{uid}" x="-40%" y="-40%" width="180%" height="180%">
<feGaussianBlur stdDeviation="{blur}" result="b"/>
<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>'''


def hero():
    uid = "ch"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" width="640" height="400" role="img" aria-hidden="true">
<defs>
<linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#071428"/><stop offset=".55" stop-color="#0a1a33"/><stop offset="1" stop-color="#0b3a66"/>
</linearGradient>
<radialGradient id="core{uid}" cx="50%" cy="42%" r="58%">
<stop offset="0" stop-color="#7ad0ff"/><stop offset=".28" stop-color="#0d8bd9"/><stop offset=".72" stop-color="#0a3d6e"/><stop offset="1" stop-color="#0a1a33"/>
</radialGradient>
<radialGradient id="halo{uid}" cx="50%" cy="50%" r="50%">
<stop offset="0" stop-color="#3aa6e6" stop-opacity=".55"/><stop offset="1" stop-color="#0d8bd9" stop-opacity="0"/>
</radialGradient>
<linearGradient id="arc{uid}" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#0d8bd9" stop-opacity="0"/><stop offset=".5" stop-color="#9ad8ff"/><stop offset="1" stop-color="#0d8bd9" stop-opacity="0"/>
</linearGradient>
<pattern id="dt{uid}" width="22" height="22" patternUnits="userSpaceOnUse">
<circle cx="2" cy="2" r=".7" fill="#7eb6d9" opacity=".22"/>
</pattern>
{glow_filter(uid, 5)}
</defs>
<rect width="640" height="400" rx="24" fill="url(#bg{uid})"/>
<rect width="640" height="400" rx="24" fill="url(#dt{uid})"/>
<circle cx="320" cy="198" r="148" fill="url(#halo{uid})"/>
<g fill="none" stroke="#7ec8f0" stroke-width=".9" opacity=".55">
<ellipse cx="320" cy="198" rx="108" ry="108"/>
<ellipse cx="320" cy="198" rx="108" ry="42"/>
<ellipse cx="320" cy="198" rx="108" ry="74"/>
<ellipse cx="320" cy="198" rx="42" ry="108"/>
<ellipse cx="320" cy="198" rx="74" ry="108"/>
<path d="M212 198 H428"/>
<path d="M320 90 V306"/>
</g>
<circle cx="320" cy="198" r="108" fill="url(#core{uid})" opacity=".28"/>
<circle cx="320" cy="198" r="18" fill="#d7f1ff" filter="url(#gw{uid})"/>
<circle cx="320" cy="198" r="7" fill="#ffffff"/>
<g fill="none" stroke="url(#arc{uid})" stroke-width="1.6" filter="url(#gw{uid})">
<path d="M78 118 C 160 86, 230 92, 292 150"/>
<path d="M86 292 C 170 318, 236 300, 292 246"/>
<path d="M562 108 C 490 78, 420 96, 356 148"/>
<path d="M554 300 C 486 328, 414 304, 356 248"/>
<path d="M320 42 C 250 70, 214 118, 214 168"/>
<path d="M320 354 C 392 328, 430 278, 428 228"/>
</g>
<g fill="#9ad8ff" filter="url(#gw{uid})">
<circle cx="78" cy="118" r="3.2"/><circle cx="86" cy="292" r="3.2"/>
<circle cx="562" cy="108" r="3.2"/><circle cx="554" cy="300" r="3.2"/>
<circle cx="320" cy="42" r="3.2"/><circle cx="320" cy="354" r="3.2"/>
<circle cx="214" cy="168" r="2.4"/><circle cx="428" cy="228" r="2.4"/>
</g>
<g fill="none" stroke="#3aa6e6" stroke-width="1" opacity=".45">
<path d="M48 200 H118"/><path d="M522 200 H592"/>
<path d="M48 200 l8 -5 M48 200 l8 5"/><path d="M592 200 l-8 -5 M592 200 l-8 5"/>
</g>
</svg>'''


def icon_phone():
    uid = "ph"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" width="96" height="96" role="img" aria-hidden="true">
<defs>
<linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#143056"/><stop offset="1" stop-color="#0a1a33"/>
</linearGradient>
<linearGradient id="ic{uid}" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#9ad8ff"/><stop offset="1" stop-color="#0d8bd9"/>
</linearGradient>
{glow_filter(uid, 2.4)}
</defs>
<rect width="96" height="96" rx="22" fill="url(#bg{uid})"/>
<circle cx="48" cy="48" r="26" fill="#0d8bd9" opacity=".16"/>
<path d="M34 30.5c0-2.2 1.8-4 4-4h4.2c1.6 0 3 1 3.6 2.5l2.2 5.4c.6 1.5.2 3.2-1 4.2l-2.4 2c1.8 4.2 5.2 7.6 9.4 9.4l2-2.4c1-1.2 2.7-1.6 4.2-1l5.4 2.2c1.5.6 2.5 2 2.5 3.6V58c0 2.2-1.8 4-4 4h-1.2C45.2 62 34 50.8 34 31.7v-1.2z" fill="none" stroke="url(#ic{uid})" stroke-width="2.2" stroke-linejoin="round" filter="url(#gw{uid})"/>
<path d="M58 28c6.2 1.2 11 6 12.2 12.2" fill="none" stroke="#7ec8f0" stroke-width="1.6" stroke-linecap="round" opacity=".9"/>
<path d="M58 22.5c9.2 1.6 16.4 8.8 18 18" fill="none" stroke="#3aa6e6" stroke-width="1.4" stroke-linecap="round" opacity=".55"/>
</svg>'''


def icon_email():
    uid = "em"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" width="96" height="96" role="img" aria-hidden="true">
<defs>
<linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#0d8bd9"/><stop offset="1" stop-color="#0a1a33"/>
</linearGradient>
<linearGradient id="ic{uid}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c5e8fb"/>
</linearGradient>
{glow_filter(uid, 2.2)}
</defs>
<rect width="96" height="96" rx="22" fill="url(#bg{uid})"/>
<circle cx="48" cy="48" r="26" fill="#ffffff" opacity=".08"/>
<rect x="24" y="32" width="48" height="32" rx="5" fill="none" stroke="url(#ic{uid})" stroke-width="2.1" filter="url(#gw{uid})"/>
<path d="M26 36.5 L48 52 L70 36.5" fill="none" stroke="#9ad8ff" stroke-width="1.8" stroke-linejoin="round"/>
</svg>'''


def skyline_shell(uid, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 200" width="640" height="200" role="img" aria-hidden="true">
<defs>
<linearGradient id="sky{uid}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#0a1a33"/><stop offset=".62" stop-color="#0d3a66"/><stop offset="1" stop-color="#0d8bd9"/>
</linearGradient>
<linearGradient id="sil{uid}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#d7f1ff"/><stop offset=".35" stop-color="#3aa6e6"/><stop offset="1" stop-color="#0a1a33"/>
</linearGradient>
<linearGradient id="sil2{uid}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#9ad8ff"/><stop offset="1" stop-color="#0b2748"/>
</linearGradient>
<linearGradient id="fade{uid}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#0a1a33" stop-opacity="0"/><stop offset="1" stop-color="#0a1a33" stop-opacity=".55"/>
</linearGradient>
<pattern id="dt{uid}" width="20" height="20" patternUnits="userSpaceOnUse">
<circle cx="1.5" cy="1.5" r=".6" fill="#9ad8ff" opacity=".18"/>
</pattern>
{glow_filter(uid, 3.5)}
</defs>
<rect width="640" height="200" fill="url(#sky{uid})"/>
<rect width="640" height="200" fill="url(#dt{uid})"/>
{body}
<rect y="148" width="640" height="52" fill="url(#fade{uid})"/>
<path d="M0 168 H640" fill="none" stroke="#9ad8ff" stroke-width=".8" opacity=".45"/>
</svg>'''


def shanghai():
    uid = "sh"
    body = f'''
<g fill="url(#sil2{uid})" opacity=".55">
<rect x="28" y="108" width="34" height="60"/><rect x="70" y="92" width="28" height="76"/>
<rect x="430" y="100" width="32" height="68"/><rect x="470" y="84" width="26" height="84"/>
<rect x="548" y="112" width="40" height="56"/><rect x="596" y="96" width="24" height="72"/>
</g>
<g fill="url(#sil{uid})">
<path d="M118 168 V86 L132 74 L146 86 V168 Z"/>
<rect x="116" y="100" width="32" height="2.2" opacity=".55"/>
<rect x="114" y="118" width="36" height="2.2" opacity=".45"/>
<rect x="112" y="136" width="40" height="2.2" opacity=".4"/>
<path d="M168 168 L176 70 H214 L222 168 Z"/>
<rect x="188" y="80" width="16" height="12" rx="1.5" fill="#0a1a33" opacity=".35"/>
<path d="M246 168 C 242 124, 254 86, 268 52 C 286 86, 296 126, 290 168 Z"/>
<path d="M332 168 V124" stroke="#d7f1ff" stroke-width="2.2" fill="none"/>
<path d="M332 96 V58" stroke="#d7f1ff" stroke-width="1.8" fill="none"/>
<path d="M332 42 V24" stroke="#d7f1ff" stroke-width="1.3" fill="none"/>
<circle cx="332" cy="112" r="16"/>
<circle cx="332" cy="50" r="10"/>
<circle cx="332" cy="20" r="3.2" fill="#9ad8ff" filter="url(#gw{uid})"/>
<path d="M316 168 L324 132 H340 L348 168 Z"/>
<rect x="372" y="78" width="36" height="90"/>
<rect x="512" y="70" width="30" height="98"/>
</g>
<g fill="none" stroke="#d7f1ff" stroke-width=".7" opacity=".28">
<path d="M380 90 H400 M380 104 H400 M380 118 H400 M380 132 H400 M380 146 H400"/>
<path d="M518 84 H536 M518 98 H536 M518 112 H536 M518 126 H536 M518 140 H536"/>
</g>'''
    return skyline_shell(uid, body)


def shenzhen():
    uid = "sz"
    body = f'''
<g fill="url(#sil2{uid})" opacity=".5">
<rect x="24" y="118" width="36" height="50"/><rect x="68" y="104" width="26" height="64"/>
<rect x="500" y="108" width="34" height="60"/><rect x="544" y="92" width="28" height="76"/>
<rect x="584" y="120" width="36" height="48"/>
</g>
<g fill="url(#sil{uid})">
<path d="M112 168 V124 H214 V168 Z"/>
<path d="M104 124 L163 92 L222 124 Z"/>
<rect x="236" y="78" width="28" height="90"/>
<path d="M250 78 V52" stroke="#d7f1ff" stroke-width="1.4" fill="none"/>
<path d="M286 168 V86 C 286 68, 328 68, 328 86 V168 Z"/>
<path d="M352 168 L360 42 H396 L404 168 Z"/>
<path d="M378 42 V22" stroke="#d7f1ff" stroke-width="1.5" fill="none"/>
<circle cx="378" cy="18" r="2.6" fill="#9ad8ff" filter="url(#gw{uid})"/>
<rect x="424" y="88" width="34" height="80"/>
<rect x="468" y="74" width="24" height="94"/>
</g>
<g fill="none" stroke="#d7f1ff" stroke-width=".7" opacity=".28">
<path d="M128 136 H198 M128 148 H198"/>
<path d="M242 92 H258 M242 106 H258 M242 120 H258 M242 134 H258 M242 148 H258"/>
<path d="M366 58 H390 M366 74 H390 M366 90 H390 M366 106 H390 M366 122 H390 M366 138 H390"/>
</g>'''
    return skyline_shell(uid, body)


def hongkong():
    uid = "hk"
    body = f'''
<path d="M0 168 L0 126 L46 104 L92 122 L148 88 L206 118 L262 96 L328 124 L392 82 L456 116 L520 98 L578 120 L640 106 L640 168 Z" fill="#1a5f96" opacity=".55"/>
<path d="M0 168 L0 140 L70 128 L140 138 L214 122 L292 140 L370 124 L448 138 L530 126 L640 136 L640 168 Z" fill="#0d3a66" opacity=".7"/>
<g fill="url(#sil2{uid})" opacity=".55">
<rect x="36" y="96" width="22" height="72"/><rect x="500" y="108" width="28" height="60"/><rect x="572" y="118" width="30" height="50"/>
</g>
<g fill="url(#sil{uid})">
<rect x="156" y="64" width="26" height="104"/>
<rect x="188" y="82" width="22" height="86"/>
<path d="M232 168 V78 L256 56 L280 78 V168 Z"/>
<path d="M232 78 L256 168 L280 78" fill="none" stroke="#d7f1ff" stroke-width=".8" opacity=".45"/>
<rect x="300" y="70" width="28" height="98"/>
<rect x="336" y="54" width="24" height="114"/>
<rect x="368" y="88" width="32" height="80"/>
<rect x="410" y="76" width="26" height="92"/>
<rect x="448" y="98" width="36" height="70"/>
</g>
<g fill="none" stroke="#d7f1ff" stroke-width=".7" opacity=".28">
<path d="M162 78 H176 M162 92 H176 M162 106 H176 M162 120 H176 M162 134 H176 M162 148 H176"/>
<path d="M342 68 H354 M342 82 H354 M342 96 H354 M342 110 H354 M342 124 H354 M342 138 H354"/>
</g>'''
    return skyline_shell(uid, body)


def offices_link(lang):
    uid = "lk" + ("z" if lang == "zh" else "e")
    labels = ("上海", "深圳", "香港") if lang == "zh" else ("Shanghai", "Shenzhen", "Hong Kong")
    nodes = ((128, 168), (320, 108), (512, 176))
    parts = []
    for (x, y), label in zip(nodes, labels):
        parts.append(f'<circle cx="{x}" cy="{y}" r="22" fill="#0d8bd9" opacity=".16"/>')
        parts.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#d7f1ff" filter="url(#gw{uid})"/>')
        parts.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#ffffff"/>')
        parts.append(
            f'<text x="{x}" y="{y + 38}" text-anchor="middle" fill="#d7f1ff" '
            f'font-family="{FONT}" font-size="15" font-weight="500" letter-spacing=".04em">{label}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 280" width="640" height="280" role="img" aria-hidden="true">
<defs>
<linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#071428"/><stop offset="1" stop-color="#0a1a33"/>
</linearGradient>
<linearGradient id="arc{uid}" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#0d8bd9" stop-opacity=".15"/><stop offset=".5" stop-color="#9ad8ff"/><stop offset="1" stop-color="#0d8bd9" stop-opacity=".15"/>
</linearGradient>
<pattern id="dt{uid}" width="22" height="22" patternUnits="userSpaceOnUse">
<circle cx="2" cy="2" r=".7" fill="#7eb6d9" opacity=".22"/>
</pattern>
{glow_filter(uid, 4)}
</defs>
<rect width="640" height="280" rx="20" fill="url(#bg{uid})"/>
<rect width="640" height="280" rx="20" fill="url(#dt{uid})"/>
<path d="M128 168 C 190 92, 258 78, 320 108" fill="none" stroke="url(#arc{uid})" stroke-width="1.7" filter="url(#gw{uid})"/>
<path d="M320 108 C 390 78, 456 104, 512 176" fill="none" stroke="url(#arc{uid})" stroke-width="1.7" filter="url(#gw{uid})"/>
<path d="M128 168 C 250 230, 400 236, 512 176" fill="none" stroke="#3aa6e6" stroke-width="1.1" opacity=".45"/>
{''.join(parts)}
</svg>'''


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
    write("offices-link-zh.svg", offices_link("zh"))
    write("offices-link-en.svg", offices_link("en"))
    old_map = os.path.join(OUT, "offices-map.svg")
    if os.path.exists(old_map):
        os.remove(old_map)
        print("removed", old_map)
