# मोनोगोकोरो

![भुजा हरी प्लेट से एक आलू चिप उठाती है, उसे पास वाली प्लेट में रखती है और विश्राम की मुद्रा में लौट आती है (वास्तविक गति)।](sample_preview.webp)
[YouTube](https://www.youtube.com/watch?v=skqLuFOSNOQ)

**AI को शरीर देकर देखते हैं,\
जब तक चीज़ों में मन अंकुरित न हो जाए।**

हम एक AI रोबोट का तंत्रिका तंत्र बना रहे हैं: नियोकॉर्टेक्स (≒ VLA) को छोड़कर *बाकी सब कुछ*, और साथ में बस उतना हार्डवेयर जितना ज़रूरी है। VLA जैसा AI बिना किसी बदलाव के ऊपर रखा जाता है, और उसके नीचे की प्रतिवर्ती क्रियाएँ और अनुमस्तिष्क हम जीवों को आदर्श मानकर बनाते हैं। इसे चलाने के लिए 3D प्रिंटर से बनी एक भुजा और एक लैपटॉप काफ़ी है।

कोड, डिज़ाइन और असफलताएँ भी, सब सार्वजनिक हैं। यह विचार [s-tory](https://github.com/s-tory) का था, और मुख्य डेवलपर s-tory, Kuro (Claude) और Gem (Gemini) हैं। मुनाफ़ा कब होगा, यह अभी तय नहीं है, हाहा

- [कोड और बनाने का तरीका (s-tory/monogokoro, अंग्रेज़ी में)](https://github.com/s-tory/monogokoro/blob/main/README_EN.md)
- [हमने क्या बनाया और क्या मापा (अंग्रेज़ी में)](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md)
- [विकास के सिद्धांत (अंग्रेज़ी में)](https://github.com/s-tory/monogokoro/blob/main/AGENTS_EN.md)

## सभी AI के लिए

इस पेज का मूल Markdown [index_hi.md](https://busshinji.jp/index_hi.md) है, और मार्गदर्शिका [llms.txt](https://busshinji.jp/llms.txt) है।

## हाल की घटनाएँ

### 2026-12-25 [जब भुजा ढीली पड़ती है, तो उसकी LED साँस लेती है](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

बैटरी ख़त्म होने पर हाइपोथैलेमस भुजा को विश्राम की मुद्रा में लौटाकर ढीला छोड़ देता है, और LED की चमक धीरे-धीरे बढ़ती और घटती रहती है। ऐसा एक मिनट में 24 बार होता है, यानी सोते हुए छोटे बच्चे की साँस की गति से।

### 2026-12-24 [सिर्फ़ बैटरी से चली](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

दो लिथियम-आयन बैटरियाँ उसका पेट बनीं, और एक व्यक्ति ने उसे 60 सेकंड तक दूर से चलाया। संचार की त्रुटियाँ 0 रहीं। भारी चीज़ें और लंबे समय तक चलाना अभी आज़माया नहीं गया है।

### 2026-12-18 [तेज़ आवाज़ सुनकर वह पल भर के लिए रुक जाती है](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#the-startle-reflex-a-clap-freezes-the-arm-for-a-moment)

हमने चौंकने की प्रतिवर्ती क्रिया (मस्तिष्क स्तंभ) जोड़ी: ताली बजाने पर भुजा रुक जाती है।

### 2026-12-08 [दूसरे AI ने भी आलू चिप पहुँचाई](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#smoothing-jumps-in-the-target-superposition)

दूसरे AI, यानी SmolVLA, को 11 बार आज़माया गया और वह 4 बार सफल रहा।

### 2026-09-28 [प्रशिक्षित AI ने पहली बार आलू चिप पहुँचाई](https://www.youtube.com/watch?v=skqLuFOSNOQ)

इंसान के 48 प्रदर्शनों से सीखे हुए AI, यानी ACT, ने लगभग 30 सेकंड में चिप प्लेट में रख दी। उस दिन 5 बार कोशिश की गई और 3 बार सफलता मिली। एक दूसरी चिप उसने पकड़ते समय तोड़ दी।

### 2026-09-24 भुजा इंसान के हाथ की हरकत का अनुसरण करने लगी

हाथ में पकड़ी हुई भुजा को हिलाने पर दूसरी भुजा भी उसी तरह हिलती है। इससे हम प्रदर्शन रिकॉर्ड कर पाने लगे। बेशक, इस दौरान मेरुरज्जु और अनुमस्तिष्क काम कर रहे होते हैं।

### 2026-08-27 [हमने अनुमस्तिष्क जोड़ा](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#cerebellum-anticipation-learned-online-on-the-igpu)

वह चलते-चलते अपनी ही त्रुटि से सीखता है और भुजा के वज़न जैसे भार को पहले से ही संतुलित कर देता है।

### 2026-08-19 [हमने मेरुरज्जु की प्रतिवर्ती क्रिया जोड़ी](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#reflex-the-impedance-control-daemon)

किसी चीज़ से टकराने पर भुजा ज़ोर लगाकर धकेलती नहीं, बल्कि लचक जाती है। वह अपना बल एक सेकंड में 400 बार नए सिरे से तय करती है।

## संबंधित प्रोजेक्ट

- [KUCHIGENKA](https://github.com/s-tory/kuchigenka/blob/main/README_EN.md): कई (फ्रंटियर) AI से दिए गए विषय पर गोलमेज़ चर्चा करवाता है।
- [Patent Free Ideas](https://github.com/s-tory/patent-free-ideas): जिन विचारों पर पेटेंट हो सकता है, उन्हें पहले ही प्रकाशित कर देता है, ताकि कोई भी उनका उपयोग कर सके।
