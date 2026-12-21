# -*- coding: utf-8 -*-
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_prototype as B
from content_zh_net import ZH as ZN
from content_zh_info import ZH3 as ZF
from content_en_net import EN as ENN
from content_en_info import EN3 as ENF

def merge(*ds):
    o={}
    for d in ds: o.update(d)
    return o
C={"zh-CN":merge(ZN,ZF),"en":merge(ENN,ENF)}
ROOT=B.ROOT

NEWS_GRAPHIC='''<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="ONE LINK" preserveAspectRatio="xMidYMid slice"><defs><radialGradient id="ng{u}" cx="50%" cy="40%" r="70%"><stop offset="0" stop-color="#0f4c9a"/><stop offset=".6" stop-color="#0a2c64"/><stop offset="1" stop-color="#05132a"/></radialGradient></defs><rect width="640" height="300" fill="url(#ng{u})"/><g fill="#dcefff" opacity=".7"><circle cx="60" cy="40" r="1.3"/><circle cx="150" cy="80" r="1"/><circle cx="230" cy="30" r="1.4"/><circle cx="410" cy="50" r="1.1"/><circle cx="520" cy="90" r="1.3"/><circle cx="590" cy="35" r="1"/><circle cx="330" cy="70" r="1"/><circle cx="90" cy="130" r="1"/><circle cx="560" cy="150" r="1.1"/></g><g fill="none" stroke="#6cc8ff" stroke-opacity=".45" stroke-width="1"><path d="M0 250 60 222 120 236 180 200 240 214 300 176 360 196 420 168 480 190 540 160 600 184 640 170"/><path d="M0 272 70 250 140 262 210 232 280 246 350 214 420 230 490 204 560 222 640 200"/><path d="M60 222 70 250M180 200 210 232M300 176 350 214M420 168 490 204M540 160 560 222M120 236 140 262M240 214 280 246M360 196 420 230M480 190 560 222"/><path d="M0 250 70 250 120 236 210 232 240 214 350 214 420 168 490 204 540 160 640 200"/></g><image href="{logo}" x="262" y="92" width="116" height="25"/></svg>'''
_gid=[0]
def graphic(P):
    _gid[0]+=1
    return NEWS_GRAPHIC.replace("{u}",str(_gid[0])).replace("{logo}",P["assets"]+"img/logo-white.png")

def crumbs(P,t,items):
    parts=['<a href="%s">%s</a>'%(P["home"],t["crumb_home"])]
    for label,href in items:
        parts.append('<a href="%s">%s</a>'%(href,label) if href else '<span>%s</span>'%label)
    return '<div class="crumbs">'+'<span>/</span>'.join(parts)+'</div>'

def hero(P,t,title,lead,cr):
    return '<section class="page-hero"><div class="hero-bg"></div><div class="wrap">%s<h1>%s</h1>%s</div></section>'%(cr,title,('<p class="lead">%s</p>'%lead) if lead else "")

def photo_hero(cls,title,lead,cr):
    return '<section class="page-hero %s"><div class="hero-bg" aria-hidden="true"></div><div class="wrap">%s<h1>%s</h1>%s</div></section>'%(cls,cr,title,('<p class="lead">%s</p>'%lead) if lead else "")

def cta(P,t):
    return '<section class="cta"><div class="wrap"><div><h2>%s</h2><p>%s</p></div><div class="actions"><a class="btn btn-primary" href="%s">%s</a><a class="btn btn-ghost" href="tel:4008630102">%s</a></div></div></section>'%(t["cta_h"],t["cta_p"],P["contact"],t["cta_b1"],t["cta_tel"])

FEAT_ICONS=[
'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8"/><path d="M8 12h8M12 8v8"/></svg>',
'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h16M4 12h10M4 17h13"/></svg>',
'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="5" width="16" height="14" rx="2"/><path d="M8 9h8M8 13h5"/></svg>',
'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 4 7v6c0 5 3.5 7.5 8 9 4.5-1.5 8-4 8-9V7z"/></svg>',
'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="12" r="2.2"/><circle cx="18" cy="7" r="2.2"/><circle cx="18" cy="17" r="2.2"/><path d="M8 12h8M16.2 8.6 8.8 11M16.2 15.4 8.8 13"/></svg>',
'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
]
CHIP_MARK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5 10 17l9-10"/></svg>'

def feat(items,cls):
    out='<div class="feat chips %s">'%cls
    for i,(a,b) in enumerate(items):
        chip=" chip-only" if not b else ""
        out+='<div class="feat-card%s"><span class="feat-ico" aria-hidden="true">%s</span><span class="n">%02d</span><b>%s</b>%s</div>'%(chip,FEAT_ICONS[i%len(FEAT_ICONS)],i+1,a,('<p>%s</p>'%b) if b else "")
    return out+'</div>'

def render_blocks(svc,ui):
    out=""
    for kind,h,data,*rest in svc.get("blocks",[]):
        cls=rest[0] if rest else ""
        if kind=="feat":
            out+='<div class="blk"><h4>%s</h4>%s</div>'%(h,feat(data,cls))
        elif kind=="checks":
            chips="".join('<li><span class="chip-ico">%s</span><span>%s</span></li>'%(CHIP_MARK,x) for x in data)
            out+='<div class="blk"><h4>%s</h4><ul class="chip-list %s">%s</ul></div>'%(h,cls,chips)
        elif kind=="duo":
            (ph,pl)=data; (sh,sl)=rest[0]
            pain="".join('<li><span>%s</span></li>'%x for x in pl)
            sol="".join('<li><span>%s</span></li>'%x for x in sl)
            out+='<div class="blk duo"><div class="pain"><h4>%s</h4><ul class="duo-chips">%s</ul></div><div class="sol"><h4>%s</h4><ul class="duo-chips">%s</ul></div></div>'%(ph,pain,sh,sol)
        elif kind=="scene":
            a,b=svc["scene_labels"]
            cards=""
            for name,needs,sols in svc["scenes"]:
                cards+='<div><h5>%s</h5><dl><dt>%s</dt>%s<dt>%s</dt>%s</dl></div>'%(name,a,"".join('<dd>%s</dd>'%x for x in needs),b,"".join('<dd>%s</dd>'%x for x in sols))
            out+='<div class="blk"><h4>%s</h4><div class="scene3">%s</div></div>'%(h,cards)
        elif kind=="scene3":
            cards="".join('<div><h5>%s</h5><p style="margin:0;font-size:15px">%s</p></div>'%(a,b) for a,b in data)
            out+='<div class="blk"><h4>%s</h4><div class="scene3">%s</div></div>'%(h,cards)
    return out

def net_art(P, lang, sid):
    loc="zh-cn" if lang=="zh-CN" else "en"
    src="%simg/network/%s/%s.svg"%(P["assets"],loc,sid)
    return '<figure class="svc-art"><img src="%s" alt="" width="640" height="400" aria-hidden="true"></figure>'%src

def network(lang):
    t=B.T[lang]; c=C[lang]; P=B.paths(lang,"network/"); ui=c["ui"]
    loc="zh-cn" if lang=="zh-CN" else "en"
    sub='<nav class="subnav"><div class="wrap">'+"".join('<a href="#%s">%s</a>'%(g["id"],g["name"]) for g in c["groups"])+'</div></nav>'
    body=hero(P,t,c["net_title"],c["net_lead"],crumbs(P,t,[(c["net_title"],None)]))
    ov='<div class="ov-grid">'
    for g in c["groups"]:
        ov+='<div class="ov"><h3>%s</h3><ul>%s</ul></div>'%(g["name"],"".join('<li><a href="#%s"><span>%s</span><span>→</span></a></li>'%(it["id"],it["name"]) for it in g["items"]))
    ov+='</div>'
    icons='<div class="net-ico-row">'
    for g in c["groups"]:
        for it in g["items"]:
            icons+='<a href="#%s"><img src="%simg/network/%s/%s.svg" alt="" width="640" height="400" aria-hidden="true"><span>%s</span></a>'%(it["id"],P["assets"],loc,it["id"],it["name"])
    icons+='</div>'
    body+='<main class="net-page">'+sub+'<section class="net-overview"><div class="wrap"><div class="sec-head"><span class="eyebrow">%s</span><h2>%s</h2></div>%s%s</div></section>'%(ui["overview"],c["net_title"],icons,ov)
    svc_i=0
    for g in c["groups"]:
        body+='<section class="grp-intro" id="%s"><div class="wrap"><div class="grp-head"><h2>%s</h2></div></div></section>'%(g["id"],g["name"])
        for it in g["items"]:
            intro="".join('<p>%s</p>'%p for p in it["intro"])
            outro='<p class="note-line" style="margin-top:28px;font-size:16px;color:var(--text)">%s</p>'%it["outro"] if it.get("outro") else ""
            flip=" flip" if svc_i%2 else ""
            band=" alt" if svc_i%2 else ""
            body+='<section class="svc-band%s"><div class="wrap"><article class="svc%s" id="%s"><div class="svc-split"><div class="svc-copy"><span class="cat">%s</span><h3>%s</h3><div class="intro">%s</div></div>%s</div>%s%s</article></div></section>'%(band,flip,it["id"],g["name"],it["title"],intro,net_art(P,lang,it["id"]),render_blocks(it,ui),outro)
            svc_i+=1
    body+=cta(P,t)+'</main>'
    body+='<script>document.querySelectorAll(".nav a").forEach(function(a){a.addEventListener("click",function(){document.body.classList.remove("menu-open")})})</script>'
    return B.page(lang, c["net_title"]+" | ONE LINK", body, "network", "network/")

def tabs(P,c,active):
    return '<div class="list-hero-tabs"><a href="%s" class="%s">%s</a><a href="%s" class="%s">%s</a></div>'%(P["news"],"on" if active=="news" else "",c["news_title"],P["careers"],"on" if active=="careers" else "",c["careers_title"])

def excerpt(n,lang):
    txt=[x for k,x in n["body"] if k=="p"][0]
    lim=90 if lang=="zh-CN" else 200
    return txt if len(txt)<=lim else txt[:lim].rstrip()+"…"

def news_list(lang):
    t=B.T[lang]; c=C[lang]; P=B.paths(lang,"news/"); ui=c["ui"]
    items=""
    for n in c["news"]:
        items+='<a class="nitem" href="%s/"><div class="thumb">%s</div><div class="body"><time>%s</time><h3>%s</h3><p>%s</p><span class="more">%s →</span></div></a>'%(n["slug"],graphic(P),n["date"],n["title"],excerpt(n,lang),ui["read_more"])
    info=t["nav"][4][1]
    s=photo_hero("news-hero",c["news_title"],c["news_lead"],crumbs(P,t,[(info,None),(c["news_title"],None)]))
    s+='<main><section><div class="wrap">%s<div class="nlist">%s</div></div></section>%s</main>'%(tabs(P,c,  "news"),items,cta(P,t))
    return B.page(lang, c["news_title"]+" | ONE LINK", s, "news", "news/")

def news_detail(lang,i):
    t=B.T[lang]; c=C[lang]; n=c["news"][i]; P=B.paths(lang,"news/%s/"%n["slug"]); ui=c["ui"]
    content=""
    for k,x in n["body"]:
        content+=('<h3>%s</h3>' if k=="h" else '<p>%s</p>')%x
    newer=c["news"][i-1] if i>0 else None
    older=c["news"][i+1] if i+1<len(c["news"]) else None
    colon="：" if lang=="zh-CN" else ": "
    pg='<div class="pager"><span>%s</span><a href="%s">%s</a><span>%s</span></div>'%(
        ('<a href="../%s/">← %s%s%s</a>'%(newer["slug"],ui["prev"],colon,newer["title"])) if newer else "",
        P["news"],ui["back_news"],
        ('<a href="../%s/">%s%s%s →</a>'%(older["slug"],ui["next"],colon,older["title"])) if older else "")
    info=t["nav"][4][1]
    s='<main><section><div class="wrap"><article class="article">%s<div class="meta"><time>%s</time><span>%s</span></div><h1>%s</h1><div class="banner">%s</div><div class="content">%s</div>%s</article></div></section>%s</main>'%(
        crumbs(P,t,[(info,None),(c["news_title"],P["news"]),(n["title"],None)]).replace('class="crumbs"','class="crumbs" style="color:var(--muted);margin-bottom:28px"'),
        n["date"],c["news_title"],n["title"],graphic(P),content,pg,cta(P,t))
    return B.page(lang, n["title"].replace("&amp;","&")+" | ONE LINK", s, "news", "news/%s/"%n["slug"])

def careers(lang):
    t=B.T[lang]; c=C[lang]; P=B.paths(lang,"careers/"); ui=c["ui"]
    jobs=""
    for j in c["jobs"]:
        jobs+='<a class="job" href="%s/"><div><h3>%s</h3><div class="m"><span>%s %s</span></div></div><span class="go">%s →</span></a>'%(j["slug"],j["title"],ui["posted"],j["date"],ui["view_job"])
    info=t["nav"][4][1]
    s=photo_hero("careers-hero",c["careers_title"],c["careers_lead"],crumbs(P,t,[(info,None),(c["careers_title"],None)]))
    s+='<main><section><div class="wrap">%s<div class="jobs">%s</div></div></section>%s</main>'%(tabs(P,c,"careers"),jobs,cta(P,t))
    return B.page(lang, c["careers_title"]+" | ONE LINK", s, "careers", "careers/")

def job_detail(lang,i):
    t=B.T[lang]; c=C[lang]; j=c["jobs"][i]; P=B.paths(lang,"careers/%s/"%j["slug"]); ui=c["ui"]
    secs="".join('<h2>%s</h2><ol>%s</ol>'%(h,"".join('<li>%s</li>'%x for x in items)) for h,items in j["sections"])
    info=t["nav"][4][1]
    s=hero(P,t,j["title"],"",crumbs(P,t,[(info,None),(c["careers_title"],P["careers"]),(j["title"],None)]))
    colon="：" if lang=="zh-CN" else ": "
    side='<aside class="side-card job-side"><h3>%s</h3><p style="margin:0 0 6px">%s%s<a href="mailto:MARKETING@ONE-LINK.NET">MARKETING@ONE-LINK.NET</a></p><p style="margin:0">%s%s<a href="tel:4008630102">400-863-0102</a></p><a class="btn btn-primary apply" href="mailto:MARKETING@ONE-LINK.NET?subject=%s">%s</a><a class="apply" style="display:block;text-align:center;margin-top:14px;color:#0072ce;font-weight:600" href="%s">← %s</a></aside>'%(ui["apply"],ui["apply_note"],colon,t["f_tel"],colon,j["title"].replace(" ","%20"),ui["apply"],P["careers"],ui["back_jobs"])
    s+='<main><section><div class="wrap job-detail"><div><p style="color:var(--muted);font-size:14.5px">%s %s</p>%s</div>%s</div></section>%s</main>'%(ui["posted"],j["date"],secs,side,cta(P,t))
    return B.page(lang, j["title"]+" | "+c["careers_title"]+" | ONE LINK", s, "job", "careers/%s/"%j["slug"])

PHONE_ICO='<span class="contact-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.3 1.8.6 2.6a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.5-1.1a2 2 0 0 1 2.1-.4c.8.3 1.7.5 2.6.6A2 2 0 0 1 22 16.9z"/></svg></span>'
EMAIL_ICO='<span class="contact-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></span>'

def contact(lang):
    t=B.T[lang]; c=C[lang]; k=c["contact"]; P=B.paths(lang,"contact/")
    zh = lang=="zh-CN"
    photos=[
        ("office-shanghai.webp", "上海城市夜景" if zh else "Shanghai skyline at night"),
        ("office-shenzhen.webp", "深圳城市夜景" if zh else "Shenzhen skyline at night"),
        ("office-hongkong.webp", "香港维港夜景" if zh else "Hong Kong Victoria Harbour at night"),
    ]
    offices="".join(
        '<article class="card contact-card contact-office"><img class="contact-sky" src="%simg/contact/%s" alt="%s" width="800" height="450" loading="lazy"><div class="contact-office-body"><b>%s</b><span>%s</span></div></article>'
        %(P["assets"], photos[i][0], photos[i][1], city, a) for i,(city,a) in enumerate(zip(t["cities"],t["addrs"]))
    )
    s='<section class="page-hero contact-hero"><div class="hero-bg" aria-hidden="true"></div><div class="wrap">%s<h1>%s</h1><p class="lead">%s</p></div></section>'%(
        crumbs(P,t,[(k["title"],None)]), k["title"], k["lead"])
    phone_note="业务咨询与合作洽谈" if zh else "Business enquiries and partnerships"
    email_note="方案与报价请发邮件" if zh else "Send us your requirements for a proposal or quote"
    call_btn="一键拨打" if zh else "Call now"
    mail_btn="发送邮件" if zh else "Send email"
    s+='''<main class="contact-main"><section><div class="wrap">
<div class="contact-reach">
<article class="card contact-card contact-reach-card">%s<b>%s</b><a class="contact-value" href="tel:4008630102">400-863-0102</a><p class="contact-note">%s</p><a class="contact-btn" href="tel:4008630102">%s</a></article>
<article class="card contact-card contact-reach-card">%s<b>%s</b><a class="contact-value" href="mailto:MARKETING@ONE-LINK.NET">MARKETING@ONE-LINK.NET</a><p class="contact-note">%s</p><a class="contact-btn" href="mailto:MARKETING@ONE-LINK.NET">%s</a></article>
</div>
<h2 class="contact-offices-h">%s</h2>
<div class="contact-offices">%s</div>
</div></section></main>'''%(PHONE_ICO,k["phone_h"],phone_note,call_btn,EMAIL_ICO,k["email_h"],email_note,mail_btn,k["offices_h"],offices)
    return B.page(lang, k["title"]+" | ONE LINK", s, "contact", "contact/")

def write(path,txt):
    full=os.path.join(ROOT,path)
    os.makedirs(os.path.dirname(full),exist_ok=True)
    open(full,"w",encoding="utf-8").write(txt)

for lang,d in (("zh-CN","zh-cn"),("en","en")):
    write(f"{d}/network/index.html",network(lang))
    write(f"{d}/news/index.html",news_list(lang))
    for i,n in enumerate(C[lang]["news"]): write(f"{d}/news/{n['slug']}/index.html",news_detail(lang,i))
    write(f"{d}/careers/index.html",careers(lang))
    for i,j in enumerate(C[lang]["jobs"]): write(f"{d}/careers/{j['slug']}/index.html",job_detail(lang,i))
    write(f"{d}/contact/index.html",contact(lang))
print("inner ok")
