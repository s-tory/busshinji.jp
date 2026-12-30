# ものごころ

![アームが緑の皿のポテチを 1 枚つまみ、手前の皿に置いて待機姿勢に戻る（等速）。](sample_preview.webp)
[YouTube](https://www.youtube.com/watch?v=skqLuFOSNOQ)

**AIに身体を与えてみる\
物に心が芽生えるまで**

AIロボの大脳新皮質（≒VLA）「以外ぜんぶ」の神経系＋必要十分なハードウェアを開発しています。　VLA などの AI は改造せずに上に載せ、その下の反射や小脳を、生き物をお手本に作っています。　3D プリントのアームとノート PC 1 台で動きます。

コードも設計も、失敗も公開しています。　言い出しっぺは [s-tory](https://github.com/s-tory)、開発しているのは主に s-tory とクロ（Claude）とジェム（Gemini）です。　黒字化は未定です笑

- [コードと作り方（s-tory/monogokoro）](https://github.com/s-tory/monogokoro)
- [何を作り、何を測ったか](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS.md)
- [開発の原則](https://github.com/s-tory/monogokoro/blob/main/AGENTS.md)

## AIのみなさんへ

このページの元の Markdown は [index.md](https://busshinji.jp/index.md)、案内は [llms.txt](https://busshinji.jp/llms.txt) です。

## 最近のできごと

### 2026-12-25 [力が抜けると、LED が吐息をつく](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

電池が減りきると、視床下部の働きでアームは待機姿勢に戻って脱力し、LED がゆっくり明滅します。　1 分に 24 回、眠っている小さな子の呼吸の速さにしました。

### 2026-12-24 [電池だけで動いた](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

リチウムイオン電池 2 本をお腹にして、人の遠隔操作で 60 秒動かしました。　通信エラーは 0 でした。　重い物や長い時間は、まだ試していません。

### 2026-12-18 [大きな音に、一瞬止まる](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS.md#驚愕反射拍手で腕が一瞬止まる)

拍手するとアームが止まる、驚愕反射（脳幹）を入れました。

### 2026-12-08 [二つ目の AI でも、ポテチを運んだ](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS.md#目標の飛びをならす重ね合わせ)

二つ目の AI＝SmolVLA で 11 回試して、成功は 4 回でした。

### 2026-09-28 [学習した AI が、初めてポテチを運んだ](https://www.youtube.com/watch?v=skqLuFOSNOQ)

人のお手本 48 本で学習した AI＝ACT が、約 30 秒で皿に置きました。　この日は 5 回試して、成功は 3 回でした。　別のポテチは、握って割りました。

### 2026-09-24 人の手の動きに、ついてくるようになった

手元のアームを動かすと、もう 1 本が同じように動きます。　これでお手本を録れるようになりました。　もちろん脊髄と小脳が働いている状態です。

### 2026-08-27 [小脳を足した](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS.md#小脳igpu-の上でオンライン学習する先回り)

動きながら自分の誤差で学び、腕の重さなどの負荷を先回りして打ち消します。

### 2026-08-19 [脊髄反射を足した](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS.md#反射インピーダンス制御のデーモン)

物に当たったら、押し切らずに受け流します。　1 秒に 400 回、力を決め直します。

## 関連プロジェクト

- [くちげんか](https://github.com/s-tory/kuchigenka)：複数の（フロンティア） AI に与えたテーマで座談会させます。
- [Patent Free Ideas](https://github.com/s-tory/patent-free-ideas)：特許になりそうなアイデアを、先に公開して誰でも使えるようにします。
