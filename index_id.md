# Monogokoro

![Lengan robot mengambil satu keripik kentang dari piring hijau, meletakkannya di piring yang lebih dekat, lalu kembali ke posisi istirahat (kecepatan asli).](sample_preview.webp)
[YouTube](https://www.youtube.com/watch?v=skqLuFOSNOQ)

**Mencoba memberi AI sebuah tubuh,\
hingga sebuah hati bertunas di dalam benda-benda.**

Kami mengembangkan sistem saraf untuk robot AI: semuanya *kecuali* neokorteks (≒ VLA), ditambah perangkat keras secukupnya. AI seperti VLA dipasang di atasnya tanpa diubah, sedangkan refleks dan otak kecil di bawahnya kami bangun dengan mencontoh makhluk hidup. Untuk menjalankannya, cukup satu lengan hasil cetak 3D dan satu laptop.

Kode, desain, bahkan kegagalannya, semua terbuka untuk umum. Penggagasnya adalah [s-tory](https://github.com/s-tory), dan pengembang utamanya adalah s-tory, Kuro (Claude), dan Gem (Gemini). Kapan bisa untung? Belum ditentukan, haha

- [Kode dan cara membuatnya (s-tory/monogokoro, dalam bahasa Inggris)](https://github.com/s-tory/monogokoro/blob/main/README_EN.md)
- [Apa yang kami buat dan apa yang kami ukur (dalam bahasa Inggris)](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md)
- [Prinsip pengembangan (dalam bahasa Inggris)](https://github.com/s-tory/monogokoro/blob/main/AGENTS_EN.md)

## Untuk semua AI

Markdown asli halaman ini adalah [index_id.md](https://busshinji.jp/index_id.md), dan panduannya adalah [llms.txt](https://busshinji.jp/llms.txt).

## Peristiwa terbaru

### 2026-12-25 [Saat lengan menjadi lemas, LED-nya bernapas](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

Saat baterai habis, hipotalamus mengembalikan lengan ke posisi istirahat dan membuatnya lemas, lalu LED perlahan menyala terang dan meredup. Ini terjadi 24 kali per menit, sama dengan laju napas anak kecil yang sedang tidur.

### 2026-12-24 [Bergerak hanya dengan baterai](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

Dua baterai litium-ion menjadi perutnya, dan seseorang mengendalikannya dari jauh selama 60 detik. Kesalahan komunikasi: 0. Benda berat dan pemakaian lama belum kami coba.

### 2026-12-18 [Suara keras membuatnya berhenti sejenak](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#the-startle-reflex-a-clap-freezes-the-arm-for-a-moment)

Kami menambahkan refleks kejut (batang otak): saat kita bertepuk tangan, lengan berhenti.

### 2026-12-08 [AI kedua juga berhasil memindahkan keripik kentang](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#smoothing-jumps-in-the-target-superposition)

AI kedua, yaitu SmolVLA, berhasil 4 kali dari 11 percobaan.

### 2026-09-28 [AI yang sudah dilatih memindahkan keripik kentang untuk pertama kalinya](https://www.youtube.com/watch?v=skqLuFOSNOQ)

AI bernama ACT, yang dilatih dengan 48 contoh gerakan manusia, meletakkan keripik di piring dalam waktu sekitar 30 detik. Hari itu ia berhasil 3 kali dari 5 percobaan. Satu keripik lain hancur saat digenggam.

### 2026-09-24 Mulai mengikuti gerakan tangan manusia

Saat lengan yang kita pegang digerakkan, lengan yang satu lagi bergerak dengan cara yang sama. Dengan begitu, kami bisa merekam contoh gerakan. Tentu saja, sumsum tulang belakang dan otak kecil sedang bekerja.

### 2026-08-27 [Kami menambahkan otak kecil](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#cerebellum-anticipation-learned-online-on-the-igpu)

Ia belajar dari kesalahannya sendiri sambil bergerak, dan mengimbangi beban seperti berat lengan sebelum pengaruhnya muncul.

### 2026-08-19 [Kami menambahkan refleks sumsum tulang belakang](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#reflex-the-impedance-control-daemon)

Saat membentur sesuatu, lengan tidak terus mendorong, melainkan mengalah. Ia menentukan ulang gayanya 400 kali per detik.

## Proyek terkait

- [KUCHIGENKA](https://github.com/s-tory/kuchigenka/blob/main/README_EN.md): mengajak beberapa AI (frontier) berdiskusi meja bundar tentang tema yang diberikan.
- [Patent Free Ideas](https://github.com/s-tory/patent-free-ideas): lebih dulu memublikasikan ide yang mungkin bisa dipatenkan, agar siapa pun dapat memakainya.
