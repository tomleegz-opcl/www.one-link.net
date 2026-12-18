# -*- coding: utf-8 -*-
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_prototype as B
from content_zh_net import ZH as ZN
from content_zh_ict import ZH2 as ZI
from content_zh_info import ZH3 as ZF
from content_en_net import EN as ENN
from content_en_ict import EN2 as ENI
from content_en_info import EN3 as ENF

def merge(*ds):
    o={}
    for d in ds: o.update(d)
    return o
C={"zh-CN":merge(ZN,ZI,ZF),"en":merge(ENN,ENI,ENF)}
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

def cta(P,t):
    return '<section class="cta"><div class="wrap"><div><h2>%s</h2><p>%s</p></div><div class="actions"><a class="btn btn-primary" href="%s">%s</a><a class="btn btn-ghost" href="tel:4008630102">%s</a></div></div></section>'%(t["cta_h"],t["cta_p"],P["contact"],t["cta_b1"],t["cta_tel"])

def feat(items,cls):
    out='<div class="feat %s">'%cls
    for i,(a,b) in enumerate(items):
        out+='<div><span class="n">%02d</span><b>%s</b>%s</div>'%(i+1,a,('<p>%s</p>'%b) if b else "")
    return out+'</div>'

def render_blocks(svc,ui):
    out=""
    for kind,h,data,*rest in svc.get("blocks",[]):
        cls=rest[0] if rest else ""
        if kind=="feat":
            out+='<div class="blk"><h4>%s</h4>%s</div>'%(h,feat(data,cls))
        elif kind=="checks":
            out+='<div class="blk"><h4>%s</h4><ul class="checks %s">%s</ul></div>'%(h,cls,"".join('<li>%s</li>'%x for x in data))
        elif kind=="duo":
            (ph,pl)=data; (sh,sl)=rest[0]
            out+='<div class="blk duo"><div class="pain"><h4>%s</h4><ul>%s</ul></div><div class="sol"><h4>%s</h4><ul>%s</ul></div></div>'%(ph,"".join('<li>%s</li>'%x for x in pl),sh,"".join('<li>%s</li>'%x for x in sl))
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

def network(lang):
    t=B.T[lang]; c=C[lang]; P=B.paths(lang,"network/"); ui=c["ui"]
    sub='<nav class="subnav"><div class="wrap">'+"".join('<a href="#%s">%s</a>'%(g["id"],g["name"]) for g in c["groups"])+'</div></nav>'
    body=hero(P,t,c["net_title"],c["net_lead"],crumbs(P,t,[(c["net_title"],None)]))
    ov='<div class="ov-grid">'
    for g in c["groups"]:
        ov+='<div class="ov"><h3>%s</h3><ul>%s</ul></div>'%(g["name"],"".join('<li><a href="#%s"><span>%s</span><span>→</span></a></li>'%(it["id"],it["name"]) for it in g["items"]))
    ov+='</div>'
    body+='<main>'+sub+'<section style="padding-bottom:24px"><div class="wrap"><div class="sec-head"><span class="eyebrow">%s</span><h2>%s</h2></div>%s</div></section>'%(ui["overview"],c["net_title"],ov)
    for gi,g in enumerate(c["groups"]):
        body+='<section class="%s" id="%s" style="padding-top:56px;padding-bottom:0"><div class="wrap"><div class="grp-head"><h2>%s</h2></div>'%("soft" if gi%2 else "",g["id"],g["name"])
        for it in g["items"]:
            intro="".join('<p>%s</p>'%p for p in it["intro"])
            outro='<p class="note-line" style="margin-top:28px;font-size:16px;color:var(--text)">%s</p>'%it["outro"] if it.get("outro") else ""
            body+='<article class="svc" id="%s"><div class="svc-head"><div><span class="cat">%s</span><h3>%s</h3></div><div class="intro">%s</div></div>%s%s</article>'%(it["id"],g["name"],it["title"],intro,render_blocks(it,ui),outro)
        body+='</div></section>'
    body+=cta(P,t)+'</main>'
    return B.page(lang, c["net_title"]+" | ONE LINK", body, "network", "network/")

def steps(items,cls=""):
    return '<ol class="steps %s">%s</ol>'%(cls,"".join('<li><span class="n">%02d</span><b>%s</b></li>'%(i+1,x) for i,x in enumerate(items)))

def ict_overview(lang):
    t=B.T[lang]; c=C[lang]; P=B.paths(lang,"ict/")
    cards=""
    for k,h,p in c["ict_cards"]:
        cards+='<article class="card"><h3>%s</h3><p>%s</p><a class="lnk" href="%s">%s →</a></article>'%(h,p,P[k],t["about_more"] if lang=="zh-CN" else "Learn more")
    body=hero(P,t,c["ict_title"],c["ict_lead"],crumbs(P,t,[(c["ict_title"],None)]))
    body+='<main><section><div class="wrap split"><div class="prose"><span class="eyebrow">%s</span><h2 style="font-size:clamp(26px,2.8vw,36px);margin-bottom:24px">%s</h2>%s</div><div class="svc-grid" style="grid-template-columns:1fr;gap:20px">%s</div></div></section>%s</main>'%(c["ict_title"],c["need_h"],"".join('<p>%s</p>'%p for p in c["need"]),cards,cta(P,t))
    return B.page(lang, c["ict_title"]+" | ONE LINK", body, "ict", "ict/")

def onsite(lang):
    t=B.T[lang]; c=C[lang]; o=c["onsite"]; P=B.paths(lang,"ict/onsite/")
    lab_need = "痛点" if lang=="zh-CN" else "Challenges"
    s=hero(P,t,o["title"],"",crumbs(P,t,[(c["ict_title"],P["ict"]),(o["title"],None)]))
    s+='<main><section><div class="wrap">'
    s+='<div class="blk" style="margin-top:0"><h4>%s</h4><ul class="checks">%s</ul></div>'%(o["targets_h"],"".join('<li>%s</li>'%x for x in o["targets"]))
    s+='<div class="blk"><h4>%s</h4>%s</div>'%(o["impl_h"],steps(o["impl"],"four"))
    s+='</div></section>'
    s+='<section class="soft"><div class="wrap"><div class="sec-head"><h2>%s</h2><p>%s</p></div><div class="duo"><div class="pain"><h4>%s</h4><ul>%s</ul></div><div class="sol"><h4>%s</h4><ul>%s</ul></div></div></div></section>'%(o["maint_h"],o["maint_lead"],lab_need,"".join('<li>%s</li>'%x for x in o["maint_pain"]),o["maint_sol_h"],"".join('<li>%s</li>'%x for x in o["maint_sol"]))
    s+='<section><div class="wrap"><div class="sec-head"><h2>%s</h2><p>%s</p></div><div class="blk" style="margin-top:0"><h4>%s</h4><ul class="checks two-col">%s</ul></div><div class="blk"><h4>%s</h4>%s</div></div></section>'%(o["health_h"],o["health_p"],o["health_scope_h"],"".join('<li>%s</li>'%x for x in o["health_scope"]),o["health_steps_h"],steps(o["health_steps"],"four"))
    s+='<section class="soft"><div class="wrap"><div class="sec-head"><h2>%s</h2></div><div class="feat two-col">%s</div><div class="blk"><h4>%s</h4><ul class="checks" style="grid-template-columns:1fr">%s</ul></div></div></section>'%(o["scan_h"],"".join('<div><b>%s</b><p>%s</p></div>'%(a,b) for a,b in o["scan"]),o["build_h"],"".join('<li>%s</li>'%x for x in o["build"]))
    s+='<section><div class="wrap"><div class="sec-head"><h2>%s</h2></div><div class="duo"><div class="pain"><h4>%s</h4><ul>%s</ul></div><div class="sol"><h4>%s</h4><ul>%s</ul></div></div><div class="callout" style="margin-top:32px"><h4>%s</h4><ul>%s</ul></div></div></section>'%(o["ma_h"],o["ma_pain_h"],"".join('<li>%s</li>'%x for x in o["ma_pain"]),o["ma_sol_h"],"".join('<li>%s</li>'%x for x in o["ma_sol"]),o["ma_choose_h"],"".join('<li>%s</li>'%x for x in o["ma_choose"]))
    ph=""
    for a,b,items in o["phases"]:
        ph+='<li><span class="n">%s</span><b>%s</b><ul>%s</ul></li>'%(a,b,"".join('<li style="border:0;padding:0;list-style:disc;margin-left:0">%s</li>'%x for x in items))
    s+='<section class="soft"><div class="wrap"><div class="sec-head"><h2>%s</h2><p>%s</p></div>%s<div class="blk"><h4>%s</h4><ol class="steps">%s</ol></div></div></section>'%(o["si_h"],o["si_p"],steps(o["si_steps"]),o["phases_h"],ph)
    s+=cta(P,t)+'</main>'
    return B.page(lang, o["title"].replace("&amp;","&")+" | "+c["ict_title"]+" | ONE LINK", s, "ict", "ict/onsite/")

def outsourcing(lang):
    t=B.T[lang]; c=C[lang]; o=c["outsourcing"]; P=B.paths(lang,"ict/outsourcing/")
    s=hero(P,t,o["title"],"",crumbs(P,t,[(c["ict_title"],P["ict"]),(o["title"],None)]))
    cols=""
    for h,items in o["adv"]:
        cols+='<div style="border:1px solid var(--line);border-radius:var(--r);overflow:hidden;background:#fff"><div style="background:var(--blue);color:#fff;font-weight:600;text-align:center;padding:14px 10px">%s</div><ul style="list-style:none;margin:0;padding:14px 16px;text-align:center;font-size:14.5px">%s</ul></div>'%(h,"".join('<li style="padding:7px 0;border-bottom:1px dashed var(--line)">%s</li>'%x for x in items))
    s+='<main><section><div class="wrap"><div class="sec-head"><h2>%s</h2></div><div class="adv5" style="display:grid;grid-template-columns:repeat(5,1fr);gap:18px">%s</div></div></section>'%(o["adv_h"],cols)
    s+='<section class="soft"><div class="wrap"><div class="sec-head"><h2>%s</h2><p>%s</p></div><div class="blk" style="margin-top:0"><h4>%s</h4>%s</div></div></section>'%(o["dc_h"],o["dc_p"],o["dc_feat_h"],feat(o["dc_feat"],""))
    s+='<section><div class="wrap"><div class="sec-head"><h2>%s</h2>%s</div><div class="blk" style="margin-top:0"><h4>%s</h4><p style="color:var(--muted)">%s</p>%s</div></div></section>'%(o["pm_h"],"".join('<p>%s</p>'%p for p in o["pm_p"]),o["scope_h"],o["scope_p"],steps(o["scope"]))
    s+='<section class="soft"><div class="wrap"><div class="sec-head"><h2>%s</h2><p>%s</p></div><div class="blk" style="margin-top:0"><h4>%s</h4><p>%s</p><ul class="checks">%s</ul></div></div></section>'%(o["desk_h"],o["desk_p"],o["desk_scope_h"],o["desk_scope_p"],"".join('<li>%s</li>'%x for x in o["desk_metrics"]))
    s+=cta(P,t)+'</main>'
    return B.page(lang, o["title"]+" | "+c["ict_title"]+" | ONE LINK", s, "ict", "ict/outsourcing/")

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
    info=t["nav"][5][1]
    s=hero(P,t,c["news_title"],c["news_lead"],crumbs(P,t,[(info,None),(c["news_title"],None)]))
    s+='<main><section><div class="wrap">%s<div class="nlist">%s</div></div></section>%s</main>'%(tabs(P,c,  "news"),items,cta(P,t))
    return B.page(lang, c["news_title"]+" | ONE LINK", s, "news", "news/")

def news_detail(lang,i):
    t=B.T[lang]; c=C[lang]; n=c["news"][i]; P=B.paths(lang,"news/%s/"%n["slug"]); ui=c["ui"]
    content=""
    for k,x in n["body"]:
        content+=('<h3>%s</h3>' if k=="h" else '<p>%s</p>')%x
    newer=c["news"][i-1] if i>0 else None
    older=c["news"][i+1] if i+1<len(c["news"]) else None
    pg='<div class="pager"><span>%s</span><a href="%s">%s</a><span>%s</span></div>'%(
        ('<a href="../%s/">← %s：%s</a>'%(newer["slug"],ui["prev"],newer["title"])) if newer else "",
        P["news"],ui["back_news"],
        ('<a href="../%s/">%s：%s →</a>'%(older["slug"],ui["next"],older["title"])) if older else "")
    info=t["nav"][5][1]
    s='<main><section><div class="wrap"><article class="article">%s<div class="meta"><time>%s</time><span>%s</span></div><h1>%s</h1><div class="banner">%s</div><div class="content">%s</div>%s</article></div></section>%s</main>'%(
        crumbs(P,t,[(info,None),(c["news_title"],P["news"]),(n["title"],None)]).replace('class="crumbs"','class="crumbs" style="color:var(--muted);margin-bottom:28px"'),
        n["date"],c["news_title"],n["title"],graphic(P),content,pg,cta(P,t))
    return B.page(lang, n["title"].replace("&amp;","&")+" | ONE LINK", s, "news", "news/%s/"%n["slug"])

def careers(lang):
    t=B.T[lang]; c=C[lang]; P=B.paths(lang,"careers/"); ui=c["ui"]
    jobs=""
    for j in c["jobs"]:
        jobs+='<a class="job" href="%s/"><div><h3>%s</h3><div class="m"><span>%s %s</span></div></div><span class="go">%s →</span></a>'%(j["slug"],j["title"],ui["posted"],j["date"],ui["view_job"])
    info=t["nav"][5][1]
    s=hero(P,t,c["careers_title"],c["careers_lead"],crumbs(P,t,[(info,None),(c["careers_title"],None)]))
    s+='<main><section><div class="wrap">%s<div class="jobs">%s</div></div></section>%s</main>'%(tabs(P,c,"careers"),jobs,cta(P,t))
    return B.page(lang, c["careers_title"]+" | ONE LINK", s, "careers", "careers/")

def job_detail(lang,i):
    t=B.T[lang]; c=C[lang]; j=c["jobs"][i]; P=B.paths(lang,"careers/%s/"%j["slug"]); ui=c["ui"]
    secs="".join('<h2>%s</h2><ol>%s</ol>'%(h,"".join('<li>%s</li>'%x for x in items)) for h,items in j["sections"])
    info=t["nav"][5][1]
    s=hero(P,t,j["title"],"",crumbs(P,t,[(info,None),(c["careers_title"],P["careers"]),(j["title"],None)]))
    side='<aside class="side-card job-side"><h3>%s</h3><p style="margin:0 0 6px">%s：<a href="mailto:MARKETING@ONE-LINK.NET">MARKETING@ONE-LINK.NET</a></p><p style="margin:0">%s：<a href="tel:4008630102">400-863-0102</a></p><a class="btn btn-primary apply" href="mailto:MARKETING@ONE-LINK.NET?subject=%s">%s</a><a class="apply" style="display:block;text-align:center;margin-top:14px;color:#0072ce;font-weight:600" href="%s">← %s</a></aside>'%(ui["apply"],ui["apply_note"],t["f_tel"],j["title"].replace(" ","%20"),ui["apply"],P["careers"],ui["back_jobs"])
    s+='<main><section><div class="wrap job-detail"><div><p style="color:var(--muted);font-size:14.5px">%s %s</p>%s</div>%s</div></section>%s</main>'%(ui["posted"],j["date"],secs,side,cta(P,t))
    return B.page(lang, j["title"]+" | "+c["careers_title"]+" | ONE LINK", s, "job", "careers/%s/"%j["slug"])

def contact(lang):
    t=B.T[lang]; c=C[lang]; k=c["contact"]; P=B.paths(lang,"contact/")
    offices="".join('<div class="office"><b>%s</b><span>%s</span></div>'%(city,a) for city,a in zip(t["cities"],t["addrs"]))
    opts="".join('<option>%s</option>'%x for x in k["subjects"])
    d="zh-cn" if lang=="zh-CN" else "en"
    subj="www.one-link.net 网站留言" if lang=="zh-CN" else "www.one-link.net enquiry"
    form='''<form class="form-card" action="https://formsubmit.co/marketing@one-link.net" method="POST">
<input type="hidden" name="_subject" value="%s">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="_next" value="https://www.one-link.net/%s/thanks/">
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<h2>%s</h2><p class="sub">%s</p>
<div class="frow"><div class="field"><label for="f-name">%s</label><input id="f-name" name="name" type="text" autocomplete="name"></div>
<div class="field"><label for="f-company">%s</label><input id="f-company" name="company" type="text" autocomplete="organization"></div></div>
<div class="frow"><div class="field"><label for="f-email">%s<span class="req">*</span></label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
<div class="field"><label for="f-tel">%s</label><input id="f-tel" name="tel" type="tel" autocomplete="tel"></div></div>
<div class="field"><label for="f-subject">%s</label><select id="f-subject" name="subject">%s</select></div>
<div class="field"><label for="f-content">%s<span class="req">*</span></label><textarea id="f-content" name="message" required></textarea></div>
<button class="btn btn-primary" type="submit">%s</button>
</form>'''%(subj,d,k["form_h"],k["form_sub"],k["f_name"],k["f_company"],k["f_email"],k["f_tel"],k["f_subject"],opts,k["f_content"],k["send"])
    s=hero(P,t,k["title"],k["lead"],crumbs(P,t,[(k["title"],None)]))
    s+='''<main><section><div class="wrap contact-grid"><div>
<div class="cinfo"><div class="office"><b>%s</b><a href="tel:4008630102">400-863-0102</a></div><div class="office"><b>%s</b><a href="mailto:MARKETING@ONE-LINK.NET" style="font-size:16px">MARKETING@ONE-LINK.NET</a></div></div>
<h3 style="font-size:18px;margin:28px 0 14px">%s</h3><div class="offices">%s</div></div>
<div>%s</div></div></section></main>'''%(k["phone_h"],k["email_h"],k["offices_h"],offices,form)
    return B.page(lang, k["title"]+" | ONE LINK", s, "contact", "contact/")

def write(path,txt):
    full=os.path.join(ROOT,path)
    os.makedirs(os.path.dirname(full),exist_ok=True)
    open(full,"w",encoding="utf-8").write(txt)

for lang,d in (("zh-CN","zh-cn"),("en","en")):
    write(f"{d}/network/index.html",network(lang))
    write(f"{d}/ict/index.html",ict_overview(lang))
    write(f"{d}/ict/onsite/index.html",onsite(lang))
    write(f"{d}/ict/outsourcing/index.html",outsourcing(lang))
    write(f"{d}/news/index.html",news_list(lang))
    for i,n in enumerate(C[lang]["news"]): write(f"{d}/news/{n['slug']}/index.html",news_detail(lang,i))
    write(f"{d}/careers/index.html",careers(lang))
    for i,j in enumerate(C[lang]["jobs"]): write(f"{d}/careers/{j['slug']}/index.html",job_detail(lang,i))
    write(f"{d}/contact/index.html",contact(lang))
print("inner ok")
