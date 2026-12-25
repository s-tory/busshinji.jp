"""index*.md を _site/ の HTML にする。Markdown、llms.txt、画像もそのまま置く。"""

import re
import shutil
from html import escape
from pathlib import Path

from markdown_it import MarkdownIt

HERE = Path(__file__).parent
OUT = HERE / "_site"
SITE = "https://busshinji.jp/"

# 元の Markdown、置き場所、lang、切り替えに出す名前、検索結果に出る紹介文
PAGES = [
    ("index.md", "", "ja", "日本語",
     "AIに身体を与えてみる　物に心が芽生えるまで。　AIロボの視神経＋大脳新皮質（≒VLA）「以外ぜんぶ」の神経系＋必要十分なハードウェアを開発しています。"),
    ("index_en.md", "en/", "en", "English",
     "Try giving AI a body, until a mind sprouts in things. The nervous system of an AI robot: everything except the optic nerve and the neocortex, plus hardware that is just enough for it."),
    ("index_cn.md", "cn/", "zh-Hans", "简体中文",
     "试着赋予 AI 身体，直到物萌生出心。开发 AI 机器人的神经系统：视神经＋大脑新皮层（≒VLA）“以外的全部”，以及恰好够用的硬件。"),
]
FILES = ["llms.txt", "sample_preview.webp"]

template = (HERE / "template.html").read_text(encoding="utf-8")
alternates = "\n".join(f'<link rel="alternate" hreflang="{lang}" href="{SITE}{path}">' for _, path, lang, _, _ in PAGES)

shutil.rmtree(OUT, ignore_errors=True)
for source, path, lang, _, description in PAGES:
    text = (HERE / source).read_text(encoding="utf-8")
    root = "../" if path else "./"
    body = MarkdownIt("commonmark").render(text)
    # 「### 2026-12-25 題」の日付を <time> にする
    body = re.sub(r"<h3>(\d{4}-\d\d-\d\d) (.*?)</h3>", r'<h3><time datetime="\1">\1</time>\2</h3>', body)
    body = body.replace('src="sample_preview.webp"', f'src="{root}sample_preview.webp"')
    nav = " | ".join(
        f'<b lang="{l}">{name}</b>' if p == path else f'<a href="{root}{p}" lang="{l}" hreflang="{l}">{name}</a>'
        for _, p, l, name, _ in PAGES
    )
    html = template
    for key, value in {
        "lang": lang,
        "title": re.match(r"# (.+)", text).group(1),
        "description": escape(description),
        "canonical": SITE + path,
        "markdown": root + source,
        "alternates": alternates,
        "nav": nav,
        "body": body,
    }.items():
        html = html.replace("{{" + key + "}}", value)
    (OUT / path).mkdir(parents=True, exist_ok=True)
    (OUT / path / "index.html").write_text(html, encoding="utf-8")
    shutil.copy(HERE / source, OUT / source)
for name in FILES:
    shutil.copy(HERE / name, OUT / name)
