# مونوگوکورو

![بازو یک چیپس از بشقاب سبز برمی‌دارد، آن را روی بشقاب جلویی می‌گذارد و به وضعیت استراحت برمی‌گردد (با سرعت واقعی).](sample_preview.webp)
[YouTube](https://www.youtube.com/watch?v=skqLuFOSNOQ)

**می‌کوشیم به هوش مصنوعی بدن بدهیم،\
تا روزی که در اشیا دلی جوانه بزند.**

ما دستگاه عصبی یک ربات مجهز به هوش مصنوعی را می‌سازیم: همه‌چیز به‌جز نئوکورتکس (≒ VLA)، به‌همراه سخت‌افزاری که درست به‌اندازه‌ی نیاز است. هوش مصنوعی، مانند VLA، بدون دست‌کاری روی آن قرار می‌گیرد و ما بازتاب‌ها و مخچه‌ای را که زیر آن قرار دارند، با الگو گرفتن از موجودات زنده می‌سازیم. برای اجرای آن، یک بازوی ساخته‌شده با چاپگر سه‌بعدی و یک لپ‌تاپ کافی است.

کد، طراحی و حتی شکست‌ها همه برای عموم منتشر شده‌اند. ایده از [s-tory](https://github.com/s-tory) بود و توسعه‌دهندگان اصلی s-tory و Kuro (Claude) و Gem (Gemini) هستند. اینکه کی به سود برسیم هنوز معلوم نیست، هاها

- [کد و روش ساخت (s-tory/monogokoro، به انگلیسی)](https://github.com/s-tory/monogokoro/blob/main/README_EN.md)
- [چه ساختیم و چه چیزهایی را اندازه‌گیری کردیم (به انگلیسی)](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md)
- [اصول توسعه (به انگلیسی)](https://github.com/s-tory/monogokoro/blob/main/AGENTS_EN.md)

## خطاب به همه‌ی هوش‌های مصنوعی

متن اصلی این صفحه به‌صورت Markdown در [index_fa.md](https://busshinji.jp/index_fa.md) و راهنما در [llms.txt](https://busshinji.jp/llms.txt) است.

## رویدادهای اخیر

### 2026-12-25 [وقتی بازو شل می‌شود، چراغ LED نفس می‌کشد](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

وقتی باتری تمام می‌شود، هیپوتالاموس بازو را به وضعیت استراحت برمی‌گرداند و شل می‌کند، و چراغ LED آرام روشن و خاموش می‌شود. این کار ۲۴ بار در دقیقه انجام می‌شود، یعنی با سرعت نفس کشیدن کودک خردسالی که خوابیده است.

### 2026-12-24 [فقط با باتری کار کرد](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

دو باتری لیتیوم-یون شکم آن شدند و یک نفر ۶۰ ثانیه آن را از راه دور هدایت کرد. تعداد خطاهای ارتباطی ۰ بود. اجسام سنگین و کارکرد طولانی را هنوز امتحان نکرده‌ایم.

### 2026-12-18 [صدای بلند، بازو را یک لحظه متوقف می‌کند](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#the-startle-reflex-a-clap-freezes-the-arm-for-a-moment)

بازتاب یکه‌خوردن (ساقه‌ی مغز) را اضافه کردیم: با دست زدن، بازو می‌ایستد.

### 2026-12-08 [هوش مصنوعی دوم هم چیپس را جابه‌جا کرد](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#smoothing-jumps-in-the-target-superposition)

هوش مصنوعی دوم، یعنی SmolVLA، را ۱۱ بار امتحان کردیم و ۴ بار موفق شد.

### 2026-09-28 [هوش مصنوعی آموزش‌دیده برای نخستین بار چیپس را جابه‌جا کرد](https://www.youtube.com/watch?v=skqLuFOSNOQ)

هوش مصنوعی ACT که با ۴۸ نمایش انسانی آموزش دیده بود، چیپس را در حدود ۳۰ ثانیه روی بشقاب گذاشت. آن روز ۵ بار امتحان کردیم و ۳ بار موفق شد. یک چیپس دیگر را هنگام گرفتن خرد کرد.

### 2026-09-24 حالا حرکت دست انسان را دنبال می‌کند

بازویی را که در دست داریم حرکت می‌دهیم و بازوی دیگر هم همان‌طور حرکت می‌کند. به این ترتیب توانستیم نمایش‌ها را ضبط کنیم. البته نخاع و مخچه هم در حال کار هستند.

### 2026-08-27 [مخچه را اضافه کردیم](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#cerebellum-anticipation-learned-online-on-the-igpu)

در حین حرکت از خطای خودش یاد می‌گیرد و بار ناشی از وزن بازو و مانند آن را پیشاپیش خنثی می‌کند.

### 2026-08-19 [بازتاب نخاعی را اضافه کردیم](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#reflex-the-impedance-control-daemon)

وقتی بازو به چیزی برخورد می‌کند، به‌جای فشار آوردن، نرمش نشان می‌دهد. نیروی خود را ۴۰۰ بار در ثانیه از نو تعیین می‌کند.

## پروژه‌های مرتبط

- [KUCHIGENKA](https://github.com/s-tory/kuchigenka/blob/main/README_EN.md): چند هوش مصنوعی (پیشرو) را در میزگردی دربارهٔ موضوعی که به آن‌ها داده می‌شود گرد هم می‌آورد.
- [Patent Free Ideas](https://github.com/s-tory/patent-free-ideas): ایده‌هایی را که ممکن است پتنت شوند، زودتر منتشر می‌کند تا همه بتوانند از آن‌ها استفاده کنند.
