# Monogokoro

![O braço pega uma batata chip da tigela verde, coloca no prato mais próximo e volta ao repouso (velocidade real).](sample_preview.webp)
[YouTube](https://www.youtube.com/watch?v=skqLuFOSNOQ)

**Experimentar dar um corpo à IA,\
até que uma mente brote nas coisas.**

Estamos desenvolvendo o sistema nervoso de um robô com IA: tudo *menos* o neocórtex (≒ o VLA), com o hardware estritamente necessário. IAs como os VLAs ficam por cima, sem modificações; por baixo delas, construímos os reflexos e o cerebelo tomando os seres vivos como modelo. Funciona com um braço impresso em 3D e um notebook.

O código, o projeto e até os fracassos são públicos. A ideia foi de [s-tory](https://github.com/s-tory), e os principais desenvolvedores são s-tory, Kuro (Claude) e Gem (Gemini). Quando vamos dar lucro? Ainda não está definido, rs

- [O código e como construir (s-tory/monogokoro, em inglês)](https://github.com/s-tory/monogokoro/blob/main/README_EN.md)
- [O que construímos e o que medimos (em inglês)](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md)
- [Princípios de desenvolvimento (em inglês)](https://github.com/s-tory/monogokoro/blob/main/AGENTS_EN.md)

## A todas as IAs

O Markdown original desta página é [index_pt.md](https://busshinji.jp/index_pt.md), e o guia é [llms.txt](https://busshinji.jp/llms.txt).

## Acontecimentos recentes

### 2026-12-25 [Quando o braço relaxa, o LED respira](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

Quando a bateria se esgota, o hipotálamo leva o braço de volta à posição de repouso e o deixa relaxar, e o LED acende e apaga lentamente. São 24 vezes por minuto, o ritmo da respiração de uma criança pequena dormindo.

### 2026-12-24 [Ele se moveu só com bateria](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

Com duas células de íon-lítio como barriga, o braço foi teleoperado por uma pessoa durante 60 segundos. Houve 0 erros de comunicação. Objetos pesados e longos períodos ainda não foram testados.

### 2026-12-18 [Um barulho alto o faz parar por um instante](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#the-startle-reflex-a-clap-freezes-the-arm-for-a-moment)

Adicionamos o reflexo de sobressalto (tronco encefálico): ao bater palmas, o braço para.

### 2026-12-08 [Uma segunda IA também carregou uma batata chip](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#smoothing-jumps-in-the-target-superposition)

Com a segunda IA, SmolVLA, fizemos 11 tentativas e 4 deram certo.

### 2026-09-28 [Uma IA treinada carregou uma batata chip pela primeira vez](https://www.youtube.com/watch?v=skqLuFOSNOQ)

A IA, ACT, treinada com 48 demonstrações humanas, colocou a batata no prato em cerca de 30 segundos. Nesse dia, fizemos 5 tentativas e 3 deram certo. Ela esmagou outra batata ao apertá-la.

### 2026-09-24 Ele passou a acompanhar o movimento da mão humana

Ao mover o braço que está na mão, o outro se move do mesmo jeito. Com isso, passamos a poder gravar demonstrações. Com a medula espinhal e o cerebelo em ação, claro.

### 2026-08-27 [Adicionamos um cerebelo](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#cerebellum-anticipation-learned-online-on-the-igpu)

Ele aprende com o próprio erro enquanto se move e compensa de antemão cargas como o peso do braço.

### 2026-08-19 [Adicionamos um reflexo espinhal](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#reflex-the-impedance-control-daemon)

Quando o braço bate em algo, ele cede em vez de forçar. Redefine sua força 400 vezes por segundo.

## Projetos relacionados

- [KUCHIGENKA](https://github.com/s-tory/kuchigenka/blob/main/README_EN.md): reúne várias IAs (de fronteira) em uma mesa-redonda sobre o tema dado.
- [Patent Free Ideas](https://github.com/s-tory/patent-free-ideas): publica primeiro ideias que poderiam virar patentes, para que qualquer pessoa possa usá-las.
