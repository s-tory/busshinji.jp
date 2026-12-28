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
# 並びは日本語のあと、話者数（母語＋第二言語、2026年）の多い順
PAGES = [
    ("index.md", "", "ja", "日本語",
     "AIに身体を与えてみる　物に心が芽生えるまで。　AIロボの大脳新皮質（≒VLA）「以外ぜんぶ」の神経系＋必要十分なハードウェアを開発しています。"),
    ("index_en.md", "en/", "en", "English",
     "Try giving AI a body, until a mind sprouts in things. The nervous system of an AI robot: everything except the neocortex, plus hardware that is just enough for it."),
    ("index_cn.md", "cn/", "zh-Hans", "简体中文",
     "试着赋予 AI 身体，直到物萌生出心。开发 AI 机器人的神经系统：大脑新皮层（≒VLA）“以外的全部”，以及恰好够用的硬件。"),
    ("index_hi.md", "hi/", "hi", "हिन्दी",
     "AI को शरीर देकर देखते हैं, जब तक चीज़ों में मन अंकुरित न हो जाए। AI रोबोट का तंत्रिका तंत्र: नियोकॉर्टेक्स को छोड़कर बाकी सब कुछ, और साथ में बस उतना हार्डवेयर जितना ज़रूरी है।"),
    ("index_es.md", "es/", "es", "Español",
     "Probar a darle un cuerpo a la IA, hasta que una mente brote en las cosas. El sistema nervioso de un robot con IA: todo menos el neocórtex, con el hardware justo y necesario."),
    ("index_ar.md", "ar/", "ar", "العربية",
     "نجرّب أن نمنح الذكاء الاصطناعي جسدًا، إلى أن ينبت في الأشياء قلب. الجهاز العصبي لروبوت يعمل بالذكاء الاصطناعي: كل شيء ما عدا القشرة المخية الحديثة."),
    ("index_fr.md", "fr/", "fr", "Français",
     "Essayer de donner un corps à l’IA, jusqu’à ce qu’un esprit germe dans les choses. Le système nerveux d’un robot doté d’IA : tout sauf le néocortex, avec juste ce qu’il faut de matériel."),
    ("index_bn.md", "bn/", "bn", "বাংলা",
     "AI-কে একটি শরীর দেওয়ার চেষ্টা করি, যতদিন না বস্তুর মধ্যে মন অঙ্কুরিত হয়। AI রোবটের স্নায়ুতন্ত্র: নিওকর্টেক্স বাদে বাকি সবকিছু, আর সঙ্গে ঠিক যতটুকু দরকার ততটুকু হার্ডওয়্যার।"),
    ("index_pt.md", "pt/", "pt-BR", "Português",
     "Experimentar dar um corpo à IA, até que uma mente brote nas coisas. O sistema nervoso de um robô com IA: tudo menos o neocórtex, com o hardware estritamente necessário."),
    ("index_id.md", "id/", "id", "Bahasa Indonesia",
     "Mencoba memberi AI sebuah tubuh, hingga sebuah hati bertunas di dalam benda-benda. Sistem saraf untuk robot AI: semuanya kecuali neokorteks, ditambah perangkat keras secukupnya."),
    ("index_ru.md", "ru/", "ru", "Русский",
     "Пробуем дать ИИ тело — до тех пор, пока в вещах не прорастёт душа. Нервная система ИИ-робота: всё, кроме неокортекса, и ровно столько «железа», сколько для неё нужно."),
    ("index_ta.md", "ta/", "ta", "தமிழ்",
     "AI-க்கு ஓர் உடலைக் கொடுத்துப் பார்க்கிறோம், பொருட்களில் மனம் முளைக்கும் வரை. AI ரோபோவின் நரம்பு மண்டலம்: நியோகார்டெக்ஸ் தவிர மற்ற அனைத்தும், அதோடு தேவையான அளவு வன்பொருள் மட்டும்."),
    ("index_fa.md", "fa/", "fa", "فارسی",
     "می‌کوشیم به هوش مصنوعی بدن بدهیم، تا روزی که در اشیا دلی جوانه بزند. دستگاه عصبی یک ربات مجهز به هوش مصنوعی: همه‌چیز به‌جز نئوکورتکس."),
    ("index_ko.md", "ko/", "ko", "한국어",
     "AI에게 몸을 줘 본다, 사물에 마음이 싹틀 때까지. AI 로봇의 대뇌 신피질(≒VLA)을 제외한 전부, 즉 신경계와 꼭 필요한 만큼의 하드웨어를 개발하고 있습니다."),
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
        "dir": "rtl" if lang in ("ar", "fa") else "ltr",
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
