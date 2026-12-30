# মোনোগোকোরো

![বাহুটি সবুজ প্লেট থেকে একটি আলুর চিপ তুলে সামনের প্লেটে রাখে এবং বিশ্রামের ভঙ্গিতে ফিরে যায় (বাস্তব গতি)।](sample_preview.webp)
[YouTube](https://www.youtube.com/watch?v=skqLuFOSNOQ)

**AI-কে একটি শরীর দেওয়ার চেষ্টা করি,\
যতদিন না বস্তুর মধ্যে মন অঙ্কুরিত হয়।**

আমরা একটি AI রোবটের স্নায়ুতন্ত্র তৈরি করছি: নিওকর্টেক্স (≒ VLA) *বাদে বাকি সবকিছু*, আর সঙ্গে ঠিক যতটুকু দরকার ততটুকু হার্ডওয়্যার। VLA-র মতো AI কোনো পরিবর্তন ছাড়াই উপরে বসানো হয়, আর তার নিচের প্রতিবর্ত ক্রিয়া ও লঘুমস্তিষ্ক আমরা জীবজন্তুকে আদর্শ ধরে তৈরি করি। এটি চালাতে 3D প্রিন্টারে তৈরি একটি বাহু আর একটি ল্যাপটপই যথেষ্ট।

কোড, নকশা, এমনকি ব্যর্থতাও সবার জন্য উন্মুক্ত। ভাবনাটি ছিল [s-tory](https://github.com/s-tory)-র, আর মূল ডেভেলপার হলো s-tory, Kuro (Claude) ও Gem (Gemini)। কবে মুনাফা হবে তা এখনো ঠিক হয়নি, হাহা

- [কোড ও তৈরির পদ্ধতি (s-tory/monogokoro, ইংরেজিতে)](https://github.com/s-tory/monogokoro/blob/main/README_EN.md)
- [আমরা কী তৈরি করেছি আর কী মেপেছি (ইংরেজিতে)](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md)
- [উন্নয়নের নীতিমালা (ইংরেজিতে)](https://github.com/s-tory/monogokoro/blob/main/AGENTS_EN.md)

## সব AI-এর উদ্দেশে

এই পাতার মূল Markdown হলো [index_bn.md](https://busshinji.jp/index_bn.md), আর নির্দেশিকা হলো [llms.txt](https://busshinji.jp/llms.txt)।

## সাম্প্রতিক ঘটনা

### 2026-12-25 [বাহু শিথিল হলে তার LED শ্বাস নেয়](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

ব্যাটারি ফুরিয়ে গেলে হাইপোথ্যালামাস বাহুটিকে বিশ্রামের ভঙ্গিতে ফিরিয়ে এনে শিথিল করে দেয়, আর LED ধীরে ধীরে উজ্জ্বল ও ম্লান হতে থাকে। মিনিটে ২৪ বার এমন হয়, যা ঘুমন্ত ছোট শিশুর শ্বাসের গতি।

### 2026-12-24 [শুধু ব্যাটারিতেই চলল](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

দুটি লিথিয়াম-আয়ন ব্যাটারি হলো তার পেট, আর একজন মানুষ দূর থেকে তাকে ৬০ সেকেন্ড চালাল। যোগাযোগের ত্রুটি ছিল ০টি। ভারী জিনিস বা দীর্ঘ সময় চালানো এখনো পরীক্ষা করা হয়নি।

### 2026-12-18 [জোরে শব্দ শুনলে এক মুহূর্তের জন্য থেমে যায়](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#the-startle-reflex-a-clap-freezes-the-arm-for-a-moment)

আমরা চমকে ওঠার প্রতিবর্ত ক্রিয়া (ব্রেনস্টেম) যোগ করেছি: হাততালি দিলে বাহু থেমে যায়।

### 2026-12-08 [দ্বিতীয় AI-ও আলুর চিপ বয়ে নিল](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#smoothing-jumps-in-the-target-superposition)

দ্বিতীয় AI, অর্থাৎ SmolVLA, ১১ বার চেষ্টা করে ৪ বার সফল হয়েছে।

### 2026-09-28 [প্রশিক্ষিত AI প্রথমবার আলুর চিপ বয়ে নিল](https://www.youtube.com/watch?v=skqLuFOSNOQ)

মানুষের ৪৮টি প্রদর্শন থেকে শেখা AI, অর্থাৎ ACT, প্রায় ৩০ সেকেন্ডে চিপটি প্লেটে রাখল। সেদিন ৫ বার চেষ্টা করে ৩ বার সফল হয়েছে। আরেকটি চিপ সে মুঠোয় চেপে ভেঙে ফেলেছে।

### 2026-09-24 মানুষের হাতের নড়াচড়া অনুসরণ করতে শুরু করল

হাতে ধরা বাহুটি নাড়ালে অন্য বাহুটিও একইভাবে নড়ে। এর ফলে আমরা প্রদর্শন রেকর্ড করতে পারলাম। অবশ্যই, তখন সুষুম্নাকাণ্ড ও লঘুমস্তিষ্ক কাজ করছে।

### 2026-08-27 [আমরা লঘুমস্তিষ্ক যোগ করেছি](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#cerebellum-anticipation-learned-online-on-the-igpu)

নড়াচড়া করতে করতেই সে নিজের ত্রুটি থেকে শেখে এবং বাহুর ওজনের মতো ভারের প্রভাব আগে থেকেই কাটিয়ে দেয়।

### 2026-08-19 [আমরা সুষুম্নাকাণ্ডের প্রতিবর্ত ক্রিয়া যোগ করেছি](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#reflex-the-impedance-control-daemon)

কোনো কিছুতে ধাক্কা লাগলে বাহু জোর করে ঠেলে না, বরং নমনীয় হয়ে ছাড় দেয়। সে সেকেন্ডে ৪০০ বার নিজের বল নতুন করে ঠিক করে।

## সম্পর্কিত প্রকল্প

- [KUCHIGENKA](https://github.com/s-tory/kuchigenka/blob/main/README_EN.md): একাধিক (ফ্রন্টিয়ার) AI-কে দিয়ে দেওয়া বিষয়ে গোলটেবিল আলোচনা করায়।
- [Patent Free Ideas](https://github.com/s-tory/patent-free-ideas): যেসব ভাবনা পেটেন্ট হতে পারে, সেগুলো আগেই প্রকাশ করে দেয়, যাতে যে কেউ ব্যবহার করতে পারে।
