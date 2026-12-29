import os
ROOT="/workspace/www-one-link/prototype"
EXT_ICON='<svg class="ext" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
AI="https://www.onelinkdcs.com"

T={
"zh-CN":dict(
 code="zh-CN", other="en", other_label="EN", self_label="简体",
 title_home="ONE LINK｜业界领先的智算网络服务商",
 title_about="关于 ONE LINK｜ONE LINK",
 desc="ONE LINK｜业界领先的智算网络服务商。以专业网络，赋能世界级 AI。",
 top_tel="电话 400-863-0102",
 nav=[("home","首页"),("about","关于 ONE LINK"),("network","网络业务"),("ai","智算中心服务"),("info","企业信息"),("contact","联系我们")],
 mega=[("互联网服务",[("互联网接入","network"),("域名应用加速","network")]),
       ("专线服务",[("IEPL","network"),("MPLS-VPN","network"),("云专线","network")]),
       ("SD-WAN",[("SD-WAN组网","network"),("SaaS 应用加速","network")]),
       ("SASE",[("ZTNA（零信任）","network"),("SDR（终端安全）","network"),("XDLP（数据安全）","network")])],
 info_sub=[("ONE LINK 动态","info"),("诚聘英才","info")],
 contact_btn="联系我们",
 ai_nav_tip="将在新窗口打开 ONE LINK DCS 官网 onelinkdcs.com",
 hero_kicker="ONE LINK",
 hero_h1="业界领先的@@BR@@智算网络服务商",
 hero_lead="以专业网络，赋能世界级 AI",
 hero_b1="了解网络业务", hero_b2="联系我们",
 about_eyebrow="关于我们", about_h2="关于 ONE LINK",
 about_alt="城市夜景与网络连接光弧的科技氛围图",
 about_p1="ONE LINK是一家业界领先的智算网络服务商，专注于为全球企业提供卓越的网络通信与海外ICT服务。凭借强大的技术实力和丰富的行业经验，我们在全球网络通信领域展现出卓越的服务能力，能够有效助力企业顺利出海，为其提供一站式、高效专业的ICT服务解决方案。",
 about_p2="ONE LINK DCS 专注数据中心市场，为数据中心营运商、电讯商、云端服务供应商及企业客户，提供测试及验收、机房建置、IT 设备部署、营运管理及设备维保服务。结合专业工程技术、营运管理经验及灵活服务模式，协助客户提升数据中心的营运可靠性、服务效率及成本效益。",
 about_p3="无论是网络连接、数据中心服务、云计算解决方案还是安全防护，ONE LINK都能以卓越的服务品质，帮助企业跨越地域限制，实现全球化业务拓展与数字化转型。",
 about_more="详细介绍",
 video_label="公司简介视频", video_title="了解 ONE LINK",
 lic_h="工信部运营牌照",
 lic=["固定网国内数据传送业务","互联网数据中心业务","内容分发网络业务","国内互联网虚拟专用网业务","互联网接入服务业务","国内多方通信服务业务"],
 svc_eyebrow="业务领域", svc_h2="一站式 ICT 服务",
 svc_p="从网络连接到智算中心服务，助力企业全球化业务拓展与数字化转型。",
 cards=[
  ("net","网络业务","互联网接入、专线、SD-WAN 与 SASE 安全服务，覆盖国内及东南亚地区。",["互联网服务","专线服务","SD-WAN","SASE"],"了解更多"),
  ("acc","域名应用加速","优化域名解析路径、增强网络传输效率以及智能路由调度，提升访问网站与应用的速度和稳定性。",[],"了解更多"),
 ],
 ai_h="智算中心服务", ai_p="智算中心托管服务是一种提供人工智能应用所需算力、数据和算法服务的综合性服务。",
 ai_subs=["智算中心租赁一站式服务","智算中心托管服务","智算中心值守外包服务"], ai_lnk="前往 onelinkdcs.com",
 net_eyebrow="网络业务", net_h2="连接全球的网络服务",
 net=[("互联网服务","互联网接入","为企业提供便捷、高效的互联网接入申请服务，覆盖国内以及东南亚地区。"),
      ("互联网服务","域名应用加速","提升用户访问网站、应用等服务的速度和稳定性。"),
      ("专线服务","IEPL","低网络时延和带宽保证的点对点国际专用线路连接。"),
      ("专线服务","MPLS-VPN","低延时、高安全、高稳定性的虚拟专用网络。"),
      ("专线服务","云专线","灵活的端到云、云到云的高速网络连接服务。"),
      ("SD-WAN","SD-WAN组网","软件定义广域网，从集中化控制台进行流量决策。"),
      ("SD-WAN","SaaS 应用加速","基于全球分布式边缘网络，实现海内外超低时延访问。"),
      ("SASE","ZTNA · SDR · XDLP","零信任安全访问、终端安全与数据安全。")],
 cred_eyebrow="资质与认可", cred_h2="牌照与行业认可",
 creds=[("工信部","获批固定网国内数据传送业务、互联网数据中心业务、内容分发网络业务等运营牌照"),
        ("OFCA","荣获香港通讯事务管理局 (OFCA) 颁发 SBO Licence"),
        ("APNIC","正式成为 APNIC 会员")],
 news_eyebrow="企业信息", news_h2="ONE LINK 动态",
 news=[("2026-10-09","ONE LINK 数据中心服务事业部独立网站 onelinkdcs.com 正式上线"),
       ("2026-06-10","ONE LINK 正式成立数据中心服务事业部，从香港出发服务亚洲"),
       ("2025-08-07","ONE LINK 成功入围深圳电信政企DICT合作伙伴名录"),
       ("2025-04-17","ONE LINK 正式成为APNIC会员"),
       ("2025-03-20","ONE LINK 荣获香港通讯事务管理局 (OFCA) 颁发 SBO Licence"),
       ("2024-12-06","ONE LINK获批工信部相关运营牌照")],
 cta_h="联系我们", cta_p="欢迎通过电话或联系页面与我们联系。", cta_b1="联系我们", cta_tel="400-863-0102",
 f_nav="导航菜单", f_contact="联系我们", f_tel="联系电话", f_mail="联系邮箱", f_addr="联系地址",
 cities=["上海","深圳","香港"],
 addrs=["上海市普陀区宁夏路627号中智国际人才港6号楼402室","深圳市罗湖区南湖街道嘉宾路2018号深华商业大厦2207","香港九龙黄大仙新蒲岗六合街8号六合工业大厦7楼F15室"],
 copy="Copyright © 2026 ONE LINK｜业界领先的智算网络服务商",
 # about page
 ab_lead="专注于为全球企业提供卓越的网络通信与海外ICT服务",
 ab_bri="积极响应一带一路出海号召，服务出海企业。",
 members_h="ONE LINK集团成员",
 members=["One Link (HK) Technology Co., Limited","深圳市思翊诚科技有限公司","上海百事特信息科技股份有限公司"],
 biz_eyebrow="业务领域", biz_h2="我们的业务",
 biz=[("网络业务","","互联网接入、专线、SD-WAN 与 SASE 安全服务，覆盖国内及东南亚地区。","../network/"),
      ("智算中心服务","","智算中心托管服务是一种提供人工智能应用所需算力、数据和算法服务的综合性服务。","")],
 slogan="业界领先的智算网络服务商",
 crumb_home="首页",
 menu_label="菜单",
),
"en":dict(
 code="en", other="zh-CN", other_label="简体", self_label="EN",
 title_home="ONE LINK | The Leading AI Computing Network Service Provider",
 title_about="About ONE LINK | ONE LINK",
 desc="ONE LINK — The Leading AI Computing Network Service Provider. One Link to Your AI Journey.",
 top_tel="Tel 400-863-0102",
 nav=[("home","Home"),("about","About ONE LINK"),("network","Network Services"),("ai","AI Computing Centre Services"),("info","Corporate Information"),("contact","Contact Us")],
 mega=[("Internet Services",[("Internet Access","network"),("Domain &amp; Application Acceleration","network")]),
       ("Leased Line Services",[("IEPL","network"),("MPLS-VPN","network"),("Cloud Direct Connect","network")]),
       ("SD-WAN",[("SD-WAN Networking","network"),("SaaS Application Acceleration","network")]),
       ("SASE",[("ZTNA (Zero Trust)","network"),("SDR (Endpoint Security)","network"),("XDLP (Data Security)","network")])],
 info_sub=[("ONE LINK News","info"),("Careers","info")],
 contact_btn="Contact Us",
 ai_nav_tip="Opens onelinkdcs.com in a new tab",
 hero_kicker="ONE LINK",
 hero_h1="The Leading AI Computing Network Service Provider",
 hero_lead="One Link to Your AI Journey",
 hero_b1="Explore Network Services", hero_b2="Contact Us",
 about_eyebrow="About us", about_h2="About ONE LINK",
 about_alt="Night city skyline with glowing network connection arcs",
 about_p1="ONE LINK is the leading AI computing network service provider, dedicated to delivering outstanding network communications and overseas ICT services to enterprises worldwide. With strong technical capabilities and extensive industry experience, we have demonstrated exceptional service capabilities in global network communications, effectively helping enterprises expand overseas with one-stop, efficient and professional ICT solutions.",
 about_p2="ONE LINK DCS focuses on the data centre market, providing testing and acceptance, data centre build-out, IT equipment deployment, operations management and equipment maintenance services to data centre operators, telecom carriers, cloud service providers and enterprise customers. Combining professional engineering expertise, operations management experience and flexible service models, we help customers improve the operational reliability, service efficiency and cost-effectiveness of their data centres.",
 about_p3="Whether it is network connectivity, data centre services, cloud computing solutions or security protection, ONE LINK helps enterprises overcome geographical boundaries and achieve global business expansion and digital transformation with outstanding service quality.",
 about_more="Learn more",
 video_label="Company Introduction", video_title="Discover ONE LINK",
 lic_h="MIIT operating licences",
 lic=["Domestic data transmission over fixed networks","Internet data centre (IDC) services","Content delivery network (CDN) services","Domestic Internet virtual private network (VPN) services","Internet access services","Domestic multi-party communications services"],
 svc_eyebrow="What we do", svc_h2="One-stop ICT services",
 svc_p="From network connectivity to AI computing centre services, we help enterprises expand globally and transform digitally.",
 cards=[
  ("net","Network Services","Internet access, leased lines, SD-WAN and SASE security services, covering Mainland China and Southeast Asia.",["Internet Services","Leased Line Services","SD-WAN","SASE"],"Learn more"),
  ("acc","Domain &amp; Application Acceleration","Optimised DNS resolution paths, improved network transmission efficiency and intelligent route scheduling for faster, more stable access to websites and applications.",[],"Learn more"),
 ],
 ai_h="AI Computing Centre Services", ai_p="AI computing centre hosting is a comprehensive service that provides the computing power, data and algorithm services required by AI applications.",
 ai_subs=["One-stop AI Computing Centre Leasing","AI Computing Centre Hosting","AI Computing Centre On-site Outsourcing"], ai_lnk="Visit onelinkdcs.com",
 net_eyebrow="Network services", net_h2="Network services that connect you globally",
 net=[("Internet Services","Internet Access","Convenient, efficient Internet access application services covering Mainland China and Southeast Asia."),
      ("Internet Services","Domain &amp; Application Acceleration","Faster and more stable access to websites and applications."),
      ("Leased Line Services","IEPL","Point-to-point international dedicated circuits with low latency and guaranteed bandwidth."),
      ("Leased Line Services","MPLS-VPN","Low-latency, highly secure and highly stable virtual private networks."),
      ("Leased Line Services","Cloud Direct Connect","Flexible, high-speed end-to-cloud and cloud-to-cloud network connectivity."),
      ("SD-WAN","SD-WAN Networking","A virtual WAN architecture with traffic decisions made from a centralised console."),
      ("SD-WAN","SaaS Application Acceleration","Ultra-low-latency access at home and abroad, based on a globally distributed edge network."),
      ("SASE","ZTNA · SDR · XDLP","Zero trust access, endpoint security and data security.")],
 cred_eyebrow="Credentials", cred_h2="Licences and industry recognition",
 creds=[("MIIT","Licensed for domestic data transmission over fixed networks, Internet data centre services, CDN services and more"),
        ("OFCA","Awarded a Services-Based Operator (SBO) Licence by the Hong Kong Office of the Communications Authority (OFCA)"),
        ("APNIC","Became a member of APNIC")],
 news_eyebrow="Corporate information", news_h2="ONE LINK News",
 news=[("2026-10-09","ONE LINK Data Centre Service Division Launches Dedicated Website onelinkdcs.com"),
       ("2026-06-10","ONE LINK Launches Data Centre Service Division, Serving Asia from Hong Kong"),
       ("2025-08-07","ONE LINK shortlisted in the Shenzhen Telecom government &amp; enterprise DICT partner directory"),
       ("2025-04-17","ONE LINK officially becomes an APNIC member"),
       ("2025-03-20","ONE LINK awarded an SBO Licence by the Hong Kong Office of the Communications Authority (OFCA)"),
       ("2024-12-06","ONE LINK granted MIIT operating licences")],
 cta_h="Contact us", cta_p="Get in touch with us by phone or through our contact page.", cta_b1="Contact Us", cta_tel="400-863-0102",
 f_nav="Navigation", f_contact="Contact", f_tel="Tel", f_mail="Email", f_addr="Address",
 cities=["Shanghai","Shenzhen","Hong Kong"],
 addrs=["Room 402, Building 6, Zhongzhi International Talent Port, 627 Ningxia Road, Putuo District, Shanghai","Room 2207, Shenhua Commercial Building, 2018 Jiabin Road, Nanhu Subdistrict, Luohu District, Shenzhen","Room F15, 7/F, Luk Hop Industrial Building, 8 Luk Hop Street, San Po Kong, Kowloon, Hong Kong"],
 copy="Copyright © 2026 ONE LINK — The Leading AI Computing Network Service Provider",
 ab_lead="Dedicated to delivering outstanding network communications and overseas ICT services to enterprises worldwide",
 ab_bri="Actively responding to the Belt and Road Initiative and serving enterprises going global.",
 members_h="ONE LINK Group Members",
 members=["One Link (HK) Technology Co., Limited","Shenzhen Siyicheng Technology Co., Ltd.","Shanghai Baishite Information Technology Co., Ltd."],
 biz_eyebrow="What we do", biz_h2="Our services",
 biz=[("Network Services","","Internet access, leased lines, SD-WAN and SASE security services, covering Mainland China and Southeast Asia.","../network/"),
      ("AI Computing Centre Services","","AI computing centre hosting is a comprehensive service that provides the computing power, data and algorithm services required by AI applications.","")],
 slogan="The Leading AI Computing Network Service Provider",
 crumb_home="Home",
 menu_label="Menu",
)}

ICONS={
"net":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/></svg>',
"acc":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/></svg>',
"ai":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/></svg>',
}

SUB={"internet-access":"network/#internet-access","domain-acceleration":"network/#domain-acceleration","iepl":"network/#iepl","mpls-vpn":"network/#mpls-vpn","cloud":"network/#cloud","sdwan":"network/#sdwan","saas":"network/#saas","ztna":"network/#ztna","sdr":"network/#sdr","xdlp":"network/#xdlp","news":"news/","careers":"careers/"}
MEGA_KEYS=[["internet-access","domain-acceleration"],["iepl","mpls-vpn","cloud"],["sdwan","saas"],["ztna","sdr","xdlp"]]
NEWS_SLUGS=["onelinkdcs-website-launch","dcs-division-launch","shenzhen-telecom-dict","apnic","ofca-sbo","miit-licences"]
JOB_SLUGS=["project-delivery-manager","network-operations-engineer","noc-backbone-engineer"]

def paths(lang, loc):
    # loc: path of current page within the language dir, e.g. "", "about/", "news/apnic/"
    d="zh-cn" if lang=="zh-CN" else "en"
    depth=1+loc.count("/")
    up="../"*depth
    base=up+d+"/"
    other=up+("en/" if d=="zh-cn" else "zh-cn/")+loc
    P=dict(assets=up+"assets/", home=base, about=base+"about/", network=base+"network/", info=base+"news/", contact=base+"contact/", other=other, base=base)
    for k,v in SUB.items(): P[k]=base+v
    return P

def header(t, lang, page, loc):
    P=paths(lang, loc)
    section={"home":"home","about":"about","network":"network","news":"info","job":"info","careers":"info","contact":"contact"}.get(page,"")
    def li(key,label):
        act=' class="active"' if key==section else ""
        if key=="network":
            cols=""
            for (title,items),keys in zip(t["mega"],MEGA_KEYS):
                cols+='<div class="col"><a class="col-title" href="%s">%s</a>%s</div>'%(P["network"],title,"".join('<a href="%s">%s</a>'%(P[k],n) for (n,_),k in zip(items,keys)))
            return '<li%s><a href="%s">%s<span class="caret"></span></a><div class="drop mega">%s</div></li>'%(act,P["network"],label,cols)
        if key=="ai":
            tip=t["ai_nav_tip"]
            return '<li><a class="nav-ext" href="%s" target="_blank" rel="noopener" data-tip="%s" aria-describedby="nav-ext-tip">%s%s<span id="nav-ext-tip" class="sr-only">%s</span><span class="nav-ext-hint" aria-hidden="true">%s</span></a></li>'%(AI,tip,label,EXT_ICON,tip,tip)
        if key=="info":
            return '<li%s><a href="%s">%s<span class="caret"></span></a><div class="drop">%s</div></li>'%(act,P[key],label,"".join('<a href="%s">%s</a>'%(P[k],n) for (n,_),k in zip(t["info_sub"],["news","careers"])))
        return '<li%s><a href="%s">%s</a></li>'%(act,P[key],label)
    nav="".join(li(k,l) for k,l in t["nav"])
    zh_on = "on" if lang=="zh-CN" else ""
    en_on = "on" if lang=="en" else ""
    up="../"*(1+loc.count("/"))
    langsw='<div class="lang"><a href="%szh-cn/%s" class="%s" hreflang="zh-CN">简体</a><a href="%sen/%s" class="%s" hreflang="en">EN</a></div>'%(up,loc,zh_on,up,loc,en_on)
    return f'''<div class="topbar"><div class="wrap">{langsw}</div></div>
<header class="header"><div class="wrap">
<a class="logo" href="{P["home"]}"><img src="{P["assets"]}img/logo-color.png" alt="ONE LINK" width="374" height="80"></a>
<div class="mob-lang">{langsw}</div>
<button class="burger" aria-label="{t.get("menu_label","Menu")}" aria-expanded="false" onclick="document.body.classList.toggle('menu-open')"><span></span><span></span><span></span></button>
<ul class="nav">{nav}</ul>
</div></header>'''

def footer(t, lang, loc=""):
    P=paths(lang,loc)
    def footer_li(k,l):
        if k=="ai":
            tip=t["ai_nav_tip"]
            return '<li><a class="nav-ext" href="%s" target="_blank" rel="noopener" data-tip="%s" aria-describedby="footer-ext-tip">%s%s<span id="footer-ext-tip" class="sr-only">%s</span><span class="nav-ext-hint" aria-hidden="true">%s</span></a></li>'%(AI,tip,l,EXT_ICON,tip,tip)
        return '<li><a href="%s">%s</a></li>'%(P[k],l)
    navs="".join(footer_li(k,l) for k,l in t["nav"])
    addr="".join('<li><b>%s</b><span>%s</span></li>'%(c,a) for c,a in zip(t["cities"],t["addrs"]))
    return f'''<footer class="footer" id="contact"><div class="wrap">
<div class="cols">
<div><img src="{P["assets"]}img/logo-white.png" alt="ONE LINK" width="374" height="80"><p>{t["desc"]}</p></div>
<div><h4>{t["f_nav"]}</h4><ul>{navs}</ul></div>
<div><h4>{t["f_contact"]}</h4><ul class="addr"><li><b>{t["f_tel"]}</b><span><a href="tel:4008630102">400-863-0102</a></span></li><li><b>{t["f_mail"]}</b><span><a href="mailto:marketing@one-link.net">marketing@one-link.net</a></span></li>{addr}</ul></div>
</div>
<div class="bottom"><span>{t["copy"]}</span><a class="icp" href="https://beian.miit.gov.cn/" target="_blank" rel="noopener" style="color:inherit;text-decoration:none;opacity:.85">苏ICP备2025176996号-1</a></div>
</div></footer>'''

def page(lang, title, body, page_name, loc=""):
    t=T[lang]
    P=paths(lang,loc)
    if lang=="zh-CN":
        title=title.replace(" | ", "｜")
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{t["desc"]}">
<link rel="stylesheet" href="{P["assets"]}style.css">
</head>
<body>
{header(t,lang,page_name,loc)}
{body}
{footer(t,lang,loc)}
</body>
</html>
'''

NET_SVG='''<svg class="hero-net" viewBox="0 0 560 560" fill="none" aria-hidden="true"><g stroke="#7cc3ee" stroke-opacity=".35" stroke-width="1"><circle cx="280" cy="280" r="250"/><circle cx="280" cy="280" r="180"/><circle cx="280" cy="280" r="110"/><path d="M30 280h500M280 30v500M103 103l354 354M457 103 103 457"/></g><g stroke="#7cc3ee" stroke-opacity=".7" stroke-width="1.2"><path d="M280 30 460 280 280 530 100 280Z M280 100 390 280 280 460 170 280Z M100 280 280 170 460 280 280 390Z"/></g><g fill="#9fd6f5"><circle cx="280" cy="30" r="4"/><circle cx="460" cy="280" r="4"/><circle cx="280" cy="530" r="4"/><circle cx="100" cy="280" r="4"/><circle cx="390" cy="280" r="3"/><circle cx="170" cy="280" r="3"/><circle cx="280" cy="170" r="3"/><circle cx="280" cy="390" r="3"/><circle cx="280" cy="280" r="6"/></g></svg>'''

def intro_video(lang, P):
    t=T[lang]
    slug="zh-cn" if lang=="zh-CN" else "en"
    return f'''<section class="soft intro-video" aria-labelledby="intro-video-title"><div class="wrap">
<div class="sec-head"><span class="eyebrow">{t["video_label"]}</span><h2 id="intro-video-title">{t["video_title"]}</h2></div>
<div class="intro-player"><video controls preload="none" playsinline poster="{P["assets"]}videos/poster-{slug}.jpg" width="1920" height="1080"><source src="{P["assets"]}videos/intro-{slug}.mp4" type="video/mp4"></video></div>
</div></section>'''

def home(lang):
    t=T[lang]; P=paths(lang,"")
    cards=""
    hrefs={"net":P["network"],"acc":P["network"]}
    for ic,h,p,subs,lnk in t["cards"]:
        sub='<div class="sub-links" style="margin-bottom:18px">'+"".join(f"<span class='chip-light'>{s}</span>" for s in subs)+"</div>" if subs else ""
        cards+=f'<article class="card"><div class="ico">{ICONS[ic]}</div><h3>{h}</h3><p>{p}</p>{sub}<a class="lnk" href="{hrefs[ic]}">{lnk} →</a></article>'
    ai=f'''<article class="card feature" id="ai"><div><div class="ico">{ICONS["ai"]}</div><h3>{t["ai_h"]}</h3></div><div><p>{t["ai_p"]}</p><div class="sub-links">{"".join(f'<a href="{AI}" target="_blank" rel="noopener">{s}</a>' for s in t["ai_subs"])}</div><a class="lnk" style="color:#7cc3ee;margin-top:20px" href="{AI}" target="_blank" rel="noopener">{t["ai_lnk"]} {EXT_ICON}</a></div></article>'''
    net="".join(f'<a href="{P["network"]}"><span class="cat">{c}</span><h3>{h}</h3><p>{p}</p></a>' for c,h,p in t["net"])
    creds="".join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in t["creds"])
    news="".join(f'<li><a href="{P["base"]}news/{NEWS_SLUGS[i]}/"><time>{d}</time><span class="t">{n}</span><span class="arr">→</span></a></li>' for i,(d,n) in enumerate(t["news"]))
    lic="".join(f"<li>{x}</li>" for x in t["lic"])
    body=f'''<main>
<section class="hero hero-sign"><div class="hero-bg"></div><div class="hero-terrain" aria-hidden="true"></div><div class="wrap">
<img class="hero-logo" src="{P["assets"]}img/logo-stacked-white.png" alt="ONE LINK" width="252" height="231">
<h1>{t["hero_h1"].replace('@@BR@@','<br class="mbr">')}</h1>
<p class="lead"><span>{t["hero_lead"]}</span></p>
<div class="actions"><a class="btn btn-primary" href="{P["network"]}">{t["hero_b1"]}</a><a class="btn btn-ghost" href="{P["contact"]}">{t["hero_b2"]}</a></div>
</div></section>

{intro_video(lang, P)}

<section id="about"><div class="wrap about">
<div class="about-intro"><span class="eyebrow">{t["about_eyebrow"]}</span><h2>{t["about_h2"]}</h2>
<figure class="about-art"><img src="{P["assets"]}img/about-city-night.webp" alt="{t["about_alt"]}" width="864" height="1152" loading="lazy" decoding="async"></figure></div>
<div class="body"><p>{t["about_p1"]}</p><p>{t["about_p2"]}</p><p>{t["about_p3"]}</p>
<a class="more" href="{P["about"]}">{t["about_more"]} →</a>
<div class="licences"><h3>{t["lic_h"]}</h3><ul class="chips">{lic}</ul></div></div>
</div></section>

<section class="soft" id="services"><div class="wrap">
<div class="sec-head"><span class="eyebrow">{t["svc_eyebrow"]}</span><h2>{t["svc_h2"]}</h2><p>{t["svc_p"]}</p></div>
<div class="svc-grid">{ai}{cards}</div>
</div></section>

<section id="network"><div class="wrap">
<div class="sec-head"><span class="eyebrow">{t["net_eyebrow"]}</span><h2>{t["net_h2"]}</h2></div>
<div class="net">{net}</div>
</div></section>

<section class="soft" id="news"><div class="wrap two">
<div><span class="eyebrow">{t["cred_eyebrow"]}</span><h2 style="font-size:clamp(26px,2.6vw,34px);margin-bottom:32px">{t["cred_h2"]}</h2><div class="creds">{creds}</div></div>
<div><span class="eyebrow">{t["news_eyebrow"]}</span><h2 style="font-size:clamp(26px,2.6vw,34px);margin-bottom:32px">{t["news_h2"]}</h2><ul class="news">{news}</ul></div>
</div></section>

<section class="cta"><div class="wrap"><div><h2>{t["cta_h"]}</h2><p>{t["cta_p"]}</p></div>
<div class="actions"><a class="btn btn-primary" href="{P["contact"]}">{t["cta_b1"]}</a><a class="btn btn-ghost" href="tel:4008630102">{t["cta_tel"]}</a></div></div></section>
</main>'''
    return page(lang, t["title_home"], body, "home")

def about(lang):
    t=T[lang]; P=paths(lang,"about/")
    mem="".join(f"<li>{m}</li>" for m in t["members"])
    lic="".join(f"<li>{x}</li>" for x in t["lic"])
    biz=""
    for h,sub,p,href in t["biz"]:
        is_ai = h in ("智算中心服务","AI Computing Centre Services")
        if is_ai:
            link=f'<a class="lnk" href="{AI}" target="_blank" rel="noopener">{t["ai_lnk"]} {EXT_ICON}</a>'
        elif href:
            link=f'<a class="lnk" href="{href}">{t["cards"][0][4]} →</a>'
        else:
            link=""
        subh=f'<p style="color:var(--blue);font-weight:600;font-size:14px;margin-bottom:8px">{sub}</p>' if sub else ""
        biz+=f'<article class="card">{subh}<h3>{h}</h3><p>{p}</p>{link}</article>'
    body=f'''<main>
<section class="page-hero about-hero"><div class="hero-bg" aria-hidden="true"></div><div class="wrap">
<div class="crumbs"><a href="{P["home"]}">{t["crumb_home"]}</a><span>/</span><span>{t["nav"][1][1]}</span></div>
<h1>{t["nav"][1][1]}</h1><p class="lead">{t["ab_lead"]}</p></div></section>

<section><div class="wrap split">
<div class="prose"><span class="eyebrow">{t["about_eyebrow"]}</span><h2 style="font-size:clamp(28px,3vw,40px);margin-bottom:28px">{t["about_h2"]}</h2>
<p>{t["about_p1"]}</p><p>{t["about_p2"]}</p><p>{t["about_p3"]}</p><p>{t["ab_bri"]}</p>
<div class="licences"><h3>{t["lic_h"]}</h3><ul class="chips">{lic}</ul></div></div>
<aside class="side-card"><h3>{t["members_h"]}</h3><ul class="members">{mem}</ul></aside>
</div></section>

{intro_video(lang, P)}

<div class="slogan"><div class="wrap"><p>{t["slogan"]}</p></div></div>

<section class="soft"><div class="wrap">
<div class="sec-head"><span class="eyebrow">{t["biz_eyebrow"]}</span><h2>{t["biz_h2"]}</h2></div>
<div class="biz">{biz}</div>
</div></section>

<section class="cta"><div class="wrap"><div><h2>{t["cta_h"]}</h2><p>{t["cta_p"]}</p></div>
<div class="actions"><a class="btn btn-primary" href="{P["contact"]}">{t["cta_b1"]}</a><a class="btn btn-ghost" href="tel:4008630102">{t["cta_tel"]}</a></div></div></section>
</main>'''
    return page(lang, t["title_about"], body, "about", "about/")

for lang,d in (("zh-CN","zh-cn"),("en","en")):
    os.makedirs(f"{ROOT}/{d}/about",exist_ok=True)
    open(f"{ROOT}/{d}/index.html","w",encoding="utf-8").write(home(lang))
    open(f"{ROOT}/{d}/about/index.html","w",encoding="utf-8").write(about(lang))
open(f"{ROOT}/index.html","w",encoding="utf-8").write('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=zh-cn/"><link rel="canonical" href="zh-cn/"><title>ONE LINK</title><a href="zh-cn/">ONE LINK</a>')
print("ok")
