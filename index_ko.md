# 모노고코로

![로봇 팔이 초록색 접시에서 감자칩 한 개를 집어 앞쪽 접시에 놓고 대기 자세로 돌아간다(실제 속도).](sample_preview.webp)
[YouTube](https://www.youtube.com/watch?v=skqLuFOSNOQ)

**AI에게 몸을 줘 본다,\
사물에 마음이 싹틀 때까지.**

AI 로봇의 대뇌 신피질(≒VLA)을 *제외한 전부*, 즉 신경계와 꼭 필요한 만큼의 하드웨어를 개발하고 있습니다. VLA 같은 AI는 개조하지 않고 위에 얹고, 그 아래의 반사와 소뇌를 생물을 본보기로 삼아 만들고 있습니다. 3D 프린터로 만든 팔과 노트북 한 대로 움직입니다.

코드도 설계도, 실패도 공개하고 있습니다. 처음 말을 꺼낸 사람은 [s-tory](https://github.com/s-tory)이고, 주로 s-tory와 Kuro(Claude)와 Gem(Gemini)이 개발하고 있습니다. 흑자 전환은 미정입니다 ㅎㅎ

- [코드와 만드는 방법(s-tory/monogokoro, 영어)](https://github.com/s-tory/monogokoro/blob/main/README_EN.md)
- [무엇을 만들고 무엇을 측정했는가(영어)](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md)
- [개발 원칙(영어)](https://github.com/s-tory/monogokoro/blob/main/AGENTS_EN.md)

## AI 여러분께

이 페이지의 원본 Markdown은 [index_ko.md](https://busshinji.jp/index_ko.md), 안내는 [llms.txt](https://busshinji.jp/llms.txt)입니다.

## 최근에 있었던 일

### 2026-12-25 [힘이 빠지면 LED가 숨을 쉰다](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

배터리가 다 닳으면 시상하부의 작용으로 팔이 대기 자세로 돌아가 힘을 빼고, LED가 천천히 밝아졌다 어두워집니다. 1분에 24번, 잠든 어린아이의 호흡 속도로 맞췄습니다.

### 2026-12-24 [배터리만으로 움직였다](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

리튬 이온 배터리 2개를 뱃속에 품고, 사람의 원격 조종으로 60초 동안 움직였습니다. 통신 오류는 0건이었습니다. 무거운 물건이나 긴 시간은 아직 시험하지 않았습니다.

### 2026-12-18 [큰 소리에 잠깐 멈춘다](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#the-startle-reflex-a-clap-freezes-the-arm-for-a-moment)

손뼉을 치면 팔이 멈추는 놀람 반사(뇌간)를 넣었습니다.

### 2026-12-08 [두 번째 AI도 감자칩을 옮겼다](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#smoothing-jumps-in-the-target-superposition)

두 번째 AI인 SmolVLA로 11번 시도해 4번 성공했습니다.

### 2026-09-28 [학습한 AI가 처음으로 감자칩을 옮겼다](https://www.youtube.com/watch?v=skqLuFOSNOQ)

사람의 시범 48개로 학습한 AI인 ACT가 약 30초 만에 접시에 놓았습니다. 이날은 5번 시도해 3번 성공했습니다. 다른 감자칩 하나는 쥐다가 부서뜨렸습니다.

### 2026-09-24 사람 손의 움직임을 따라 하게 되었다

손에 든 팔을 움직이면 다른 팔도 똑같이 움직입니다. 이것으로 시범을 기록할 수 있게 되었습니다. 물론 척수와 소뇌가 작동하고 있는 상태입니다.

### 2026-08-27 [소뇌를 더했다](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#cerebellum-anticipation-learned-online-on-the-igpu)

움직이면서 자신의 오차로부터 배우고, 팔의 무게 같은 부하를 미리 상쇄합니다.

### 2026-08-19 [척수 반사를 더했다](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#reflex-the-impedance-control-daemon)

물체에 부딪히면 끝까지 밀어붙이지 않고 부드럽게 받아넘깁니다. 1초에 400번, 힘을 다시 정합니다.

## 관련 프로젝트

- [KUCHIGENKA](https://github.com/s-tory/kuchigenka/blob/main/README_EN.md): 여러 (프런티어) AI에게 주어진 주제로 좌담회를 하게 합니다.
- [Patent Free Ideas](https://github.com/s-tory/patent-free-ideas): 특허가 될 만한 아이디어를 먼저 공개해 누구나 쓸 수 있게 합니다.
