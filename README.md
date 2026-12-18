# www.one-link.net 新网站

ONE LINK 官网（www.one-link.net）全新设计，简体中文（`/zh-cn/`）与英文（`/en/`）双语，带语言切换。纯静态站点，文件位于仓库根目录，可直接托管在任意静态托管服务上。

## GitHub Pages 项目页预览

预览使用 GitHub Pages 项目网址（形如 `https://<user>.github.io/www.one-link.net/`），不要绑定自定义域名，也不要改 DNS。

正式域名写在仓库根目录的 `CNAME.golive` 里（内容为 `www.one-link.net`）。预览阶段不要使用名为 `CNAME` 的文件，否则启用 Pages 后 github.io 会跳到 www.one-link.net 老站。正式上线时再把 `CNAME.golive` 改回 `CNAME`（内容不变）。

## 目录结构

- `index.html`：自动跳转到 `/zh-cn/`
- `zh-cn/`、`en/`：两种语言的页面（首页、关于 ONE LINK、网络业务、海外ICT服务、ONE LINK 动态、诚聘英才、联系我们、留言感谢页 `thanks/`）
- `assets/`：样式表、图片（Logo、首屏背景）与 `assets/videos/`（公司简介视频及封面，中文 `intro-zh-cn` / 英文 `intro-en`）
- `404.html`：页面未找到（中英双语）
- `robots.txt`、`sitemap.xml`：搜索引擎相关
- `.nojekyll`：静态托管时不做 Jekyll 处理
- `CNAME.golive`：正式域名。正式上线时改回 `CNAME`（见上）
- `tools/`：生成站点的 Python 脚本（见下）

「智算中心服务」菜单链接到 https://www.onelinkdcs.com（新标签页打开）。

## 联系表单

联系我们页的留言表单通过 FormSubmit 发送到 `marketing@one-link.net`，提交成功后跳转到 `/zh-cn/thanks/` 或 `/en/thanks/`。
注意：FormSubmit 首次收到提交时，会向该邮箱发送一封激活确认邮件，需要点击确认后表单才会开始转发。

## 重新生成

站点页面由 `tools/` 下的脚本生成：

```bash
cd tools
python3 build_prototype.py   # 首页、关于页
python3 build_inner.py       # 内页
python3 build_release.py     # 感谢页、404、robots.txt、sitemap.xml、.nojekyll
```

脚本默认输出到 `/workspace/www-one-link/prototype`（见 `build_prototype.py` 开头的 `ROOT`），如在其他环境运行请先修改 `ROOT`。
