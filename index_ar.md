# مونوغوكورو

![تلتقط الذراع رقاقة بطاطس واحدة من الوعاء الأخضر، وتضعها على الطبق القريب، ثم تعود إلى وضع الراحة (بالسرعة الحقيقية).](sample_preview.webp)
[YouTube](https://www.youtube.com/watch?v=skqLuFOSNOQ)

**نجرّب أن نمنح الذكاء الاصطناعي جسدًا،\
إلى أن ينبت في الأشياء قلب.**

نطوّر الجهاز العصبي لروبوت يعمل بالذكاء الاصطناعي: كل شيء ما عدا القشرة المخية الحديثة (≒ VLA)، مع القدر الكافي فقط من العتاد. توضع نماذج الذكاء الاصطناعي مثل VLA في الأعلى دون تعديل، ونبني تحتها المنعكسات والمخيخ على مثال الكائنات الحية. يكفي لتشغيله ذراع مطبوعة بالأبعاد الثلاثية وحاسوب محمول واحد.

الشيفرة والتصميم، وحتى الإخفاقات، كلها منشورة للجميع. صاحب الفكرة هو [s-tory](https://github.com/s-tory)، والمطوّرون الرئيسيون هم s-tory وKuro (Claude) وGem (Gemini). أما متى نحقق ربحًا، فلم يتقرر بعد، هههه

- [الشيفرة وطريقة البناء (s-tory/monogokoro، بالإنجليزية)](https://github.com/s-tory/monogokoro/blob/main/README_EN.md)
- [ما الذي بنيناه وما الذي قسناه (بالإنجليزية)](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md)
- [مبادئ التطوير (بالإنجليزية)](https://github.com/s-tory/monogokoro/blob/main/AGENTS_EN.md)

## إلى جميع نماذج الذكاء الاصطناعي

نص Markdown الأصلي لهذه الصفحة هو [index_ar.md](https://busshinji.jp/index_ar.md)، والدليل هو [llms.txt](https://busshinji.jp/llms.txt).

## أحداث حديثة

### 2026-12-25 [حين ترتخي الذراع، يتنفس مصباح LED](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

عندما تنفد البطارية، يعيد الوطاء (تحت المهاد) الذراع إلى وضع الراحة ويرخيها، فيضيء مصباح LED ويخفت ببطء. يفعل ذلك 24 مرة في الدقيقة، وهي سرعة تنفس طفل صغير نائم.

### 2026-12-24 [تحركت بالبطارية وحدها](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

جعلنا خليتين من نوع ليثيوم أيون بطنًا لها، وشغّلها شخص عن بُعد مدة 60 ثانية. كان عدد أخطاء الاتصال 0. ولم نجرّب بعد الأشياء الثقيلة ولا التشغيل الطويل.

### 2026-12-18 [صوت عالٍ يوقفها لحظة](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#the-startle-reflex-a-clap-freezes-the-arm-for-a-moment)

أضفنا منعكس الإجفال (جذع الدماغ): عند التصفيق تتوقف الذراع.

### 2026-12-08 [ذكاء اصطناعي ثانٍ نقل رقاقة بطاطس أيضًا](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#smoothing-jumps-in-the-target-superposition)

جرّبنا النموذج الثاني، SmolVLA، في 11 محاولة، ونجحت 4 منها.

### 2026-09-28 [نموذج مدرَّب ينقل رقاقة بطاطس لأول مرة](https://www.youtube.com/watch?v=skqLuFOSNOQ)

النموذج ACT، المدرَّب على 48 عرضًا توضيحيًا بشريًا، وضع الرقاقة على الطبق في نحو 30 ثانية. في ذلك اليوم جرّبناه في 5 محاولات، ونجحت 3 منها. وسحق رقاقة أخرى أثناء الإمساك بها.

### 2026-09-24 صارت تتبع حركة يد الإنسان

حين نحرّك الذراع التي نمسكها بيدنا، تتحرك الذراع الأخرى مثلها. وهكذا أصبح بإمكاننا تسجيل العروض التوضيحية. وبالطبع، كان النخاع الشوكي والمخيخ يعملان.

### 2026-08-27 [أضفنا مخيخًا](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#cerebellum-anticipation-learned-online-on-the-igpu)

يتعلم من خطئه أثناء الحركة، ويعوّض مسبقًا الأحمال مثل وزن الذراع.

### 2026-08-19 [أضفنا منعكسًا شوكيًا](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#reflex-the-impedance-control-daemon)

عندما تصطدم الذراع بشيء، تلين بدل أن تدفع بقوة. وتعيد تحديد قوتها 400 مرة في الثانية.

## مشاريع ذات صلة

- [KUCHIGENKA](https://github.com/s-tory/kuchigenka/blob/main/README_EN.md): يجمع عدة نماذج ذكاء اصطناعي (رائدة) في جلسة نقاش حول موضوع يُعطى لها.
- [Patent Free Ideas](https://github.com/s-tory/patent-free-ideas): ينشر أولًا الأفكار التي قد تصبح براءات اختراع، ليتمكن الجميع من استخدامها.
