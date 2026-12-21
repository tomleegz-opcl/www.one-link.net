# -*- coding: utf-8 -*-
"""Original flat SVG illustrations for the Network Services pages.

Writes assets/img/network/{zh-cn,en}/*.svg. Labels are localised; no new
factual claims are introduced — wording is limited to generic diagram terms
already implied by each service concept.
"""
import os

NAVY = "#0a1a33"
BLUE = "#0d8bd9"
BLUE_D = "#0a6eae"
ICE = "#e8f4fc"
MIST = "#f4f8fb"
WHITE = "#ffffff"
LINE = "#b7d4ea"
SOFT = "#7eb6d9"

LABELS = {
    "zh-cn": {
        "site": "企业站点",
        "backbone": "骨干网",
        "internet": "互联网",
        "user": "用户",
        "edge": "边缘节点",
        "origin": "源站",
        "site_a": "站点 A",
        "site_b": "站点 B",
        "dedicated": "专线",
        "hq": "总部",
        "branch": "分支",
        "dc": "数据中心",
        "cloud": "云",
        "enterprise": "企业",
        "public_cloud": "公有云",
        "controller": "控制器",
        "mpls": "MPLS",
        "lte": "LTE",
        "office": "办公",
        "fast_path": "优化路径",
        "saas": "SaaS",
        "device": "用户 / 设备",
        "identity": "身份验证",
        "apps": "应用",
        "endpoint": "终端",
        "shield": "防护",
        "data": "数据流",
        "lock": "保护",
    },
    "en": {
        "site": "Enterprise site",
        "backbone": "Backbone",
        "internet": "Internet",
        "user": "User",
        "edge": "Edge node",
        "origin": "Origin",
        "site_a": "Site A",
        "site_b": "Site B",
        "dedicated": "Dedicated line",
        "hq": "HQ",
        "branch": "Branch",
        "dc": "Data centre",
        "cloud": "Cloud",
        "enterprise": "Enterprise",
        "public_cloud": "Public cloud",
        "controller": "Controller",
        "mpls": "MPLS",
        "lte": "LTE",
        "office": "Office",
        "fast_path": "Optimised path",
        "saas": "SaaS",
        "device": "User / device",
        "identity": "Identity check",
        "apps": "Apps",
        "endpoint": "Endpoint",
        "shield": "Shield",
        "data": "Data flow",
        "lock": "Protect",
    },
}


def _defs(uid):
    return f'''<defs>
<linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#f7fbfe"/><stop offset="1" stop-color="#e4f1fa"/>
</linearGradient>
<linearGradient id="nv{uid}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#143056"/><stop offset="1" stop-color="{NAVY}"/>
</linearGradient>
<linearGradient id="bl{uid}" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#3aa6e6"/><stop offset="1" stop-color="{BLUE}"/>
</linearGradient>
<linearGradient id="gl{uid}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#eef6fc"/>
</linearGradient>
<pattern id="dt{uid}" width="28" height="28" patternUnits="userSpaceOnUse">
<circle cx="8" cy="8" r="1.1" fill="{BLUE}" opacity=".10"/>
</pattern>
</defs>'''


def _frame(uid):
    return (
        f'<rect width="640" height="400" rx="24" fill="url(#bg{uid})"/>'
        f'<rect width="640" height="400" rx="24" fill="url(#dt{uid})"/>'
        f'<rect x="1.2" y="1.2" width="637.6" height="397.6" rx="23" fill="none" stroke="{LINE}" stroke-width="1.6"/>'
    )


def _label(x, y, text, fill=NAVY, size=13, anchor="middle", weight=600):
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{fill}" '
        f'font-family="Inter, Noto Sans SC, PingFang SC, Microsoft YaHei, sans-serif" '
        f'font-size="{size}" font-weight="{weight}">{text}</text>'
    )


def _building(x, y, w, h, uid, windows=True):
    win = ""
    if windows:
        cols = 3 if w >= 70 else 2
        rows = 3 if h >= 78 else 2
        gap_x = (w - 18) / cols
        gap_y = (h - 28) / rows
        parts = []
        for r in range(rows):
            for c in range(cols):
                parts.append(
                    f'<rect x="{x + 10 + c * gap_x:.1f}" y="{y + 16 + r * gap_y:.1f}" '
                    f'width="{gap_x - 6:.1f}" height="{gap_y - 6:.1f}" rx="1.5" fill="{ICE}"/>'
                )
        win = "".join(parts)
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="url(#nv{uid})" '
        f'stroke="{NAVY}" stroke-width="2.2"/>'
        f'<rect x="{x + w * 0.38:.1f}" y="{y + h - 18}" width="{w * 0.24:.1f}" height="18" rx="2" fill="{BLUE}"/>'
        + win
    )


def _cloud(cx, cy, s, uid, fill=None):
    fill = fill or f"url(#bl{uid})"
    return (
        f'<g transform="translate({cx},{cy}) scale({s})">'
        f'<path d="M-46 10c0-16 12-28 28-28 6-16 22-26 40-26 22 0 40 16 42 38 14 2 24 14 24 28 0 16-13 28-30 28H-18C-34 50-46 38-46 22c0-4 0-8 0-12z" '
        f'fill="{fill}" stroke="{BLUE_D}" stroke-width="2.2" stroke-linejoin="round"/>'
        f"</g>"
    )


def _node(cx, cy, r, fill, stroke=NAVY):
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2.2"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{max(3, r * 0.28)}" fill="{WHITE}"/>'
    )


def _person(cx, cy, uid):
    return (
        f'<circle cx="{cx}" cy="{cy - 16}" r="12" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        f'<path d="M{cx - 20} {cy + 22}c2-16 12-24 20-24s18 8 20 24" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="2.2" stroke-linejoin="round"/>'
    )


def _device(x, y, w, h, uid):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="url(#gl{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        f'<rect x="{x + 8}" y="{y + 8}" width="{w - 16}" height="{h - 22}" rx="3" fill="{ICE}"/>'
        f'<rect x="{x + w / 2 - 10}" y="{y + h - 10}" width="20" height="4" rx="2" fill="{BLUE}"/>'
    )


def _phone(x, y, uid):
    return (
        f'<rect x="{x}" y="{y}" width="28" height="48" rx="6" fill="url(#gl{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        f'<rect x="{x + 5}" y="{y + 8}" width="18" height="30" rx="2" fill="{ICE}"/>'
        f'<circle cx="{x + 14}" cy="{y + 43}" r="2" fill="{BLUE}"/>'
    )


def _lock(cx, cy, uid):
    return (
        f'<rect x="{cx - 12}" y="{cy - 2}" width="24" height="20" rx="4" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="2"/>'
        f'<path d="M{cx - 7} {cy - 2}v-8a7 7 0 0 1 14 0v8" fill="none" stroke="{NAVY}" stroke-width="2.2" stroke-linecap="round"/>'
        f'<circle cx="{cx}" cy="{cy + 8}" r="2.4" fill="{WHITE}"/>'
    )


def _shield(cx, cy, s, uid):
    return (
        f'<g transform="translate({cx},{cy}) scale({s})">'
        f'<path d="M0-46 38-30v28c0 24-16 40-38 50C-22 38-38 22-38 2v-28z" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="2.4" stroke-linejoin="round"/>'
        f'<path d="M-14 2  -4 14 16-10" fill="none" stroke="{WHITE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        f"</g>"
    )


def svg_wrap(uid, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" width="640" height="400" '
        f'role="img" aria-hidden="true">{_defs(uid)}{_frame(uid)}{body}</svg>'
    )


def internet_access(L, uid):
    body = (
        _building(58, 148, 92, 118, uid)
        + _label(104, 292, L["site"])
        + f'<path d="M150 200 H250" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round"/>'
        + f'<circle cx="200" cy="200" r="5" fill="{BLUE}"/>'
        + f'<rect x="250" y="132" width="150" height="136" rx="18" fill="url(#gl{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        + _node(292, 176, 12, BLUE, NAVY)
        + _node(358, 176, 12, BLUE, NAVY)
        + _node(325, 226, 12, NAVY, NAVY)
        + f'<path d="M292 176 H358 M292 176 L325 226 L358 176" fill="none" stroke="{BLUE}" stroke-width="2.4"/>'
        + _label(325, 292, L["backbone"])
        + f'<path d="M400 200 H468" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round"/>'
        + _cloud(530, 188, 1.05, uid)
        + _label(530, 292, L["internet"])
        + f'<circle cx="500" cy="118" r="7" fill="{WHITE}" stroke="{BLUE}" stroke-width="2"/>'
        + f'<circle cx="568" cy="128" r="6" fill="{WHITE}" stroke="{NAVY}" stroke-width="2"/>'
        + f'<path d="M500 118 L530 150 M568 128 L548 156" fill="none" stroke="{SOFT}" stroke-width="2"/>'
    )
    return svg_wrap(uid, body)


def domain_acceleration(L, uid):
    body = (
        _person(78, 188, uid)
        + _label(78, 292, L["user"])
        + f'<path d="M112 196 C 150 196, 168 148, 206 148" fill="none" stroke="{BLUE}" stroke-width="3.4" stroke-linecap="round"/>'
        + _node(206, 148, 16, BLUE)
        + f'<path d="M222 148 H268" fill="none" stroke="{BLUE}" stroke-width="3.4" stroke-linecap="round"/>'
        + _node(286, 148, 16, BLUE)
        + f'<path d="M302 148 H348" fill="none" stroke="{BLUE}" stroke-width="3.4" stroke-linecap="round"/>'
        + _node(366, 148, 16, BLUE)
        + f'<path d="M382 148 H418" fill="none" stroke="{BLUE}" stroke-width="3.4" stroke-linecap="round"/>'
        + f'<polygon points="430,148 416,140 416,156" fill="{BLUE}"/>'
        + _label(286, 196, L["edge"])
        + _building(448, 108, 86, 112, uid)
        + _label(491, 292, L["origin"])
        + f'<path d="M112 248 C 200 292, 340 292, 448 248" fill="none" stroke="{LINE}" stroke-width="2.2" stroke-dasharray="6 7"/>'
        + _label(320, 338, L["fast_path"], BLUE, 13)
    )
    return svg_wrap(uid, body)


def iepl(L, uid):
    body = (
        _building(62, 128, 100, 128, uid)
        + _label(112, 286, L["site_a"])
        + _building(478, 128, 100, 128, uid)
        + _label(528, 286, L["site_b"])
        + f'<rect x="176" y="176" width="288" height="36" rx="18" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        + f'<path d="M196 194 H444" fill="none" stroke="{WHITE}" stroke-width="3" stroke-linecap="round"/>'
        + f'<circle cx="196" cy="194" r="6" fill="{WHITE}"/>'
        + f'<circle cx="444" cy="194" r="6" fill="{WHITE}"/>'
        + _label(320, 246, L["dedicated"], BLUE, 14)
        + f'<path d="M162 168 H176 M464 168 H478 M162 220 H176 M464 220 H478" stroke="{NAVY}" stroke-width="2.2"/>'
    )
    return svg_wrap(uid, body)


def mpls_vpn(L, uid):
    sites = [
        (108, 92, L["hq"]),
        (532, 92, L["branch"]),
        (108, 268, L["dc"]),
        (532, 268, L["cloud"]),
        (320, 58, L["branch"]),
    ]
    links = [
        (108, 118, 320, 176),
        (532, 118, 320, 176),
        (108, 268, 320, 176),
        (532, 268, 320, 176),
        (320, 84, 320, 176),
        (108, 118, 108, 268),
        (532, 118, 532, 268),
        (108, 118, 532, 118),
        (108, 268, 532, 268),
    ]
    mesh = "".join(
        f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{BLUE}" stroke-width="2.2" opacity=".85"/>'
        for x1, y1, x2, y2 in links
    )
    nodes = (
        f'<circle cx="320" cy="176" r="32" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        f'<circle cx="320" cy="176" r="9" fill="{BLUE}"/>'
        + _label(320, 226, "VPN", NAVY, 12)
    )
    pins = ""
    for x, y, name in sites:
        pins += _building(x - 26, y, 52, 50, uid, windows=True)
        if y < 70:
            pins += _label(x, y - 10, name, NAVY, 12)
        else:
            pins += _label(x, y + 70, name, NAVY, 12)
    return svg_wrap(uid, mesh + nodes + pins)


def cloud_direct(L, uid):
    body = (
        _building(56, 150, 96, 120, uid)
        + _label(104, 298, L["enterprise"])
        + f'<path d="M152 206 H236" fill="none" stroke="{BLUE}" stroke-width="3.2" stroke-linecap="round"/>'
        + f'<rect x="236" y="168" width="88" height="76" rx="12" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        + _node(280, 206, 12, BLUE)
        + f'<path d="M324 186 C 370 140, 400 140, 438 156" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'
        + f'<path d="M324 206 H438" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'
        + f'<path d="M324 226 C 370 272, 400 272, 438 256" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'
        + _cloud(500, 128, 0.72, uid)
        + _cloud(512, 206, 0.78, uid)
        + _cloud(500, 284, 0.72, uid)
        + _label(512, 338, L["public_cloud"])
    )
    return svg_wrap(uid, body)


def sdwan(L, uid):
    body = (
        f'<rect x="246" y="42" width="148" height="64" rx="14" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        + _label(320, 80, L["controller"], WHITE, 14)
        + f'<path d="M320 106 V148" fill="none" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="5 5"/>'
        + f'<circle cx="320" cy="168" r="22" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        + _building(70, 230, 78, 78, uid)
        + _building(281, 246, 78, 78, uid)
        + _building(492, 230, 78, 78, uid)
        + _label(109, 332, L["branch"])
        + _label(320, 348, L["branch"])
        + _label(531, 332, L["branch"])
        + f'<path d="M109 230 C 109 180, 250 168, 298 168" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'
        + f'<path d="M320 190 V246" fill="none" stroke="{NAVY}" stroke-width="2.6"/>'
        + f'<path d="M531 230 C 531 180, 390 168, 342 168" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'
        + f'<path d="M109 250 C 180 210, 250 300, 320 270" fill="none" stroke="{SOFT}" stroke-width="2.2" stroke-dasharray="7 6"/>'
        + f'<path d="M531 250 C 460 210, 390 300, 320 270" fill="none" stroke="{BLUE_D}" stroke-width="2.2" stroke-dasharray="2 6"/>'
        + f'<rect x="86" y="148" width="62" height="24" rx="12" fill="{WHITE}" stroke="{BLUE}" stroke-width="1.8"/>'
        + _label(117, 165, L["mpls"], BLUE, 11)
        + f'<rect x="292" y="214" width="56" height="24" rx="12" fill="{WHITE}" stroke="{NAVY}" stroke-width="1.8"/>'
        + _label(320, 231, L["lte"], NAVY, 11)
        + f'<rect x="478" y="148" width="78" height="24" rx="12" fill="{WHITE}" stroke="{BLUE}" stroke-width="1.8"/>'
        + _label(517, 165, L["internet"], BLUE, 11)
    )
    return svg_wrap(uid, body)


def saas(L, uid):
    tiles = [(448, 92), (530, 92), (448, 168), (530, 168), (448, 244), (530, 244)]
    apps = "".join(
        f'<rect x="{x}" y="{y}" width="64" height="58" rx="10" fill="url(#gl{uid})" stroke="{NAVY}" stroke-width="2"/>'
        f'<rect x="{x + 12}" y="{y + 14}" width="40" height="8" rx="4" fill="{BLUE}"/>'
        f'<rect x="{x + 12}" y="{y + 30}" width="28" height="6" rx="3" fill="{LINE}"/>'
        for x, y in tiles
    )
    body = (
        _building(52, 156, 92, 108, uid)
        + _label(98, 292, L["office"])
        + f'<path d="M144 206 C 210 206, 230 150, 300 150 S 390 206, 430 168" fill="none" stroke="{LINE}" stroke-width="2.4" stroke-dasharray="6 6"/>'
        + f'<path d="M144 214 C 220 250, 280 250, 340 214 S 400 168, 438 188" fill="none" stroke="{BLUE}" stroke-width="3.6" stroke-linecap="round"/>'
        + f'<polygon points="438,188 424,182 428,196" fill="{BLUE}"/>'
        + _label(292, 292, L["fast_path"], BLUE, 13)
        + apps
        + _label(520, 330, L["saas"])
    )
    return svg_wrap(uid, body)


def ztna(L, uid):
    body = (
        _person(92, 188, uid)
        + _phone(128, 176, uid)
        + _label(112, 292, L["device"])
        + f'<path d="M168 200 H236" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round"/>'
        + f'<rect x="236" y="128" width="168" height="144" rx="18" fill="url(#gl{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        + f'<circle cx="320" cy="178" r="28" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        + f'<path d="M308 178 l8 8 16-18" fill="none" stroke="{WHITE}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>'
        + f'<rect x="268" y="220" width="104" height="10" rx="5" fill="{ICE}"/>'
        + f'<rect x="284" y="238" width="72" height="8" rx="4" fill="{LINE}"/>'
        + _label(320, 300, L["identity"])
        + f'<path d="M404 200 H468" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round"/>'
        + f'<rect x="468" y="118" width="112" height="52" rx="10" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        + f'<rect x="468" y="182" width="112" height="52" rx="10" fill="url(#bl{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        + f'<rect x="468" y="246" width="112" height="52" rx="10" fill="{WHITE}" stroke="{NAVY}" stroke-width="2.2"/>'
        + _label(524, 150, L["apps"], WHITE, 13)
        + _label(524, 214, L["apps"], WHITE, 13)
        + _label(524, 278, L["apps"], NAVY, 13)
    )
    return svg_wrap(uid, body)


def sdr(L, uid):
    body = (
        _shield(320, 196, 1.55, uid)
        + _device(168, 214, 78, 58, uid)
        + _device(394, 214, 78, 58, uid)
        + _phone(306, 248, uid)
        + _label(207, 300, L["endpoint"])
        + _label(433, 300, L["endpoint"])
        + _label(320, 86, L["shield"], BLUE, 14)
        + f'<circle cx="168" cy="128" r="10" fill="{WHITE}" stroke="{BLUE}" stroke-width="2"/>'
        + f'<circle cx="472" cy="128" r="10" fill="{WHITE}" stroke="{BLUE}" stroke-width="2"/>'
        + f'<path d="M178 128 H230 M410 128 H462" fill="none" stroke="{SOFT}" stroke-width="2"/>'
    )
    return svg_wrap(uid, body)


def xdlp(L, uid):
    docs = (
        f'<rect x="78" y="118" width="70" height="88" rx="8" fill="{WHITE}" stroke="{NAVY}" stroke-width="2.2"/>'
        f'<rect x="92" y="138" width="42" height="6" rx="3" fill="{BLUE}"/>'
        f'<rect x="92" y="154" width="34" height="6" rx="3" fill="{LINE}"/>'
        f'<rect x="92" y="170" width="38" height="6" rx="3" fill="{LINE}"/>'
        f'<rect x="118" y="168" width="70" height="88" rx="8" fill="url(#gl{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        f'<rect x="132" y="188" width="42" height="6" rx="3" fill="{BLUE}"/>'
        f'<rect x="132" y="204" width="34" height="6" rx="3" fill="{LINE}"/>'
    )
    flows = (
        f'<path d="M200 168 H300" fill="none" stroke="{BLUE}" stroke-width="3"/>'
        f'<path d="M200 214 H300" fill="none" stroke="{SOFT}" stroke-width="3"/>'
        f'<path d="M200 256 H300" fill="none" stroke="{NAVY}" stroke-width="3"/>'
        f'<circle cx="248" cy="168" r="7" fill="{WHITE}" stroke="{BLUE}" stroke-width="2"/>'
        f'<circle cx="248" cy="214" r="7" fill="{WHITE}" stroke="{BLUE}" stroke-width="2"/>'
        f'<circle cx="248" cy="256" r="7" fill="{WHITE}" stroke="{NAVY}" stroke-width="2"/>'
    )
    body = (
        docs
        + _label(132, 292, L["data"])
        + flows
        + f'<rect x="300" y="132" width="120" height="148" rx="18" fill="url(#nv{uid})" stroke="{NAVY}" stroke-width="2.2"/>'
        + _lock(360, 196, uid)
        + _label(360, 300, L["lock"], BLUE, 14)
        + f'<path d="M420 168 H500" fill="none" stroke="{LINE}" stroke-width="3" stroke-dasharray="6 6"/>'
        + f'<path d="M420 214 H500" fill="none" stroke="{LINE}" stroke-width="3" stroke-dasharray="6 6"/>'
        + f'<path d="M420 256 H500" fill="none" stroke="{LINE}" stroke-width="3" stroke-dasharray="6 6"/>'
        + f'<rect x="500" y="146" width="78" height="120" rx="12" fill="{WHITE}" stroke="{NAVY}" stroke-width="2.2"/>'
        + f'<rect x="516" y="168" width="46" height="8" rx="4" fill="{BLUE}"/>'
        + f'<rect x="516" y="188" width="36" height="8" rx="4" fill="{LINE}"/>'
        + f'<rect x="516" y="208" width="42" height="8" rx="4" fill="{LINE}"/>'
        + f'<circle cx="560" cy="248" r="10" fill="{ICE}" stroke="{BLUE}" stroke-width="2"/>'
    )
    return svg_wrap(uid, body)


DRAW = {
    "internet-access": internet_access,
    "domain-acceleration": domain_acceleration,
    "iepl": iepl,
    "mpls-vpn": mpls_vpn,
    "cloud": cloud_direct,
    "sdwan": sdwan,
    "saas": saas,
    "ztna": ztna,
    "sdr": sdr,
    "xdlp": xdlp,
}


def write_all(root):
    for lang, labels in LABELS.items():
        dest = os.path.join(root, "assets", "img", "network", lang)
        os.makedirs(dest, exist_ok=True)
        for i, (sid, fn) in enumerate(DRAW.items(), 1):
            path = os.path.join(dest, f"{sid}.svg")
            with open(path, "w", encoding="utf-8") as f:
                f.write(fn(labels, f"{lang[:2]}{i}"))
            print(path)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    write_all(os.path.dirname(here))
