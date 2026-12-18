# -*- coding: utf-8 -*-
"""生成上线用的附加文件：感谢页、404 页、robots.txt、sitemap.xml、.nojekyll。
先运行 build_prototype.py 和 build_inner.py，再运行本脚本。"""
import os, sys, datetime
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_prototype as B
ROOT=B.ROOT
SITE="https://www.one-link.net"

TH={
 "zh-CN":dict(title="留言已提交 | ONE LINK", h="感谢您的留言", p="我们已收到您的留言，会尽快与您联系。如需紧急支持，请致电 400-863-0102。", b1="返回首页", b2="联系我们"),
 "en":dict(title="Thank You | ONE LINK", h="Thank you for your message", p="We have received your enquiry and will get back to you as soon as possible. For urgent support, please call 400-863-0102.", b1="Back to Home", b2="Contact Us"),
}

def thanks(lang):
    t=B.T[lang]; k=TH[lang]; P=B.paths(lang,"thanks/")
    body='<section class="page-hero"><div class="hero-bg"></div><div class="wrap"><h1>%s</h1></div></section>\n<main><section><div class="wrap" style="text-align:center;max-width:760px"><p style="font-size:18px">%s</p><div class="actions" style="justify-content:center;margin-top:28px"><a class="btn btn-primary" href="%s">%s</a><a class="btn btn-outline" href="%s">%s</a></div></div></section></main>'%(k["h"],k["p"],P["home"],k["b1"],P["contact"],k["b2"])
    html=B.page(lang,k["title"],body,"contact","thanks/")
    return html.replace("</title>","</title>\n<meta name=\"robots\" content=\"noindex\">",1)

def notfound():
    # 404.html 在仓库根目录。以 / 开头的根绝对路径在 GitHub Pages 项目页
    # （/www.one-link.net/）下会指到域名根而失效，因此按该文件所在的站点根
    # 写成相对路径：子路径预览和将来放在域名根目录都能用。
    zh=B.T["zh-CN"]; en=B.T["en"]
    def hdr(t,lang,loc_other):
        pass
    body_zh='''<section class="page-hero"><div class="hero-bg"></div><div class="wrap"><h1>页面未找到 / Page not found</h1><p class="lead">您访问的页面不存在或已被移动。<br>The page you are looking for does not exist or has been moved.</p></div></section>
<main><section><div class="wrap" style="text-align:center"><div class="actions" style="justify-content:center"><a class="btn btn-primary" href="zh-cn/">返回首页（简体中文）</a><a class="btn btn-outline" href="en/">Home (English)</a></div></div></section></main>'''
    html=B.page("zh-CN","页面未找到 | ONE LINK",body_zh,"","")
    # page() 按语言目录算 ../；404 在站点根，去掉这段前缀，不要再加 /。
    import re
    def fix(m):
        attr,val=m.group(1),m.group(2)
        if re.match(r'^(https?:|mailto:|tel:|#|//)',val): return m.group(0)
        v=val
        while v.startswith("../"): v=v[3:]
        while v.startswith("/"): v=v[1:]
        return '%s="%s"'%(attr,v)
    html=re.sub(r'(href|src|poster)="([^"]*)"',fix,html)
    html=html.replace("</title>","</title>\n<meta name=\"robots\" content=\"noindex\">",1)
    return html

def w(path,txt):
    full=os.path.join(ROOT,path)
    d=os.path.dirname(full)
    if d: os.makedirs(d,exist_ok=True)
    open(full,"w",encoding="utf-8").write(txt)

w("zh-cn/thanks/index.html",thanks("zh-CN"))
w("en/thanks/index.html",thanks("en"))
w("404.html",notfound())
w("robots.txt","User-agent: *\nAllow: /\nDisallow: /zh-cn/thanks/\nDisallow: /en/thanks/\n\nSitemap: %s/sitemap.xml\n"%SITE)
w(".nojekyll","")

pages=[]
for dp,ds,fs in os.walk(ROOT):
    for f in fs:
        if f!="index.html": continue
        rel=os.path.relpath(os.path.join(dp,f),ROOT)
        if rel.startswith(("tools",)): continue
        url=rel[:-len("index.html")]
        if "/thanks/" in "/"+url: continue
        pages.append(url)
pages=sorted(set(pages), key=lambda u:(u!="", u))
today=datetime.date.today().isoformat()
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for u in pages:
    if u=="": continue
    lang_dir,_,rest=u.partition("/")
    other=("en/" if lang_dir=="zh-cn" else "zh-cn/")+rest
    sm+='  <url>\n    <loc>%s/%s</loc>\n    <xhtml:link rel="alternate" hreflang="%s" href="%s/%s"/>\n    <xhtml:link rel="alternate" hreflang="%s" href="%s/%s"/>\n    <lastmod>%s</lastmod>\n  </url>\n'%(SITE,u,"zh-CN" if lang_dir=="zh-cn" else "en",SITE,u,"en" if lang_dir=="zh-cn" else "zh-CN",SITE,other,today)
sm+='</urlset>\n'
w("sitemap.xml",sm)
print("release ok", len(pages)-1, "urls")
