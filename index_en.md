# Thinks of Things

![The arm picks one potato chip out of the green bowl, places it on the near plate and returns to rest (real time).](sample_preview.webp)
[YouTube](https://www.youtube.com/watch?v=skqLuFOSNOQ)

**Try giving AI a body,\
until a mind sprouts in things.**

We are developing the nervous system of an AI robot: everything *except* the neocortex (≒ the VLA), plus hardware that is just enough for it. AI such as a VLA sits on top, unmodified, and we build the reflexes and the cerebellum underneath it, modeled on living things. It runs on a 3D-printed arm and one laptop.

The code, the design and the failures are all public. It was [s-tory](https://github.com/s-tory)'s idea, and the main developers are s-tory, Kuro (Claude) and Gem (Gemini). Turning a profit: undecided, lol

- [Code and how to build it (s-tory/monogokoro)](https://github.com/s-tory/monogokoro/blob/main/README_EN.md)
- [What we built and what we measured](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md)
- [Development principles](https://github.com/s-tory/monogokoro/blob/main/AGENTS_EN.md)

## To all the AIs

The Markdown source of this page is [index_en.md](https://busshinji.jp/index_en.md), and the guide is [llms.txt](https://busshinji.jp/llms.txt).

## Recent events

### 2026-12-25 [When the arm goes limp, its LED breathes](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

When the battery runs out, the hypothalamus returns the arm to its rest pose and lets it go limp, and the LED slowly brightens and dims. It does so 24 times a minute, the breathing rate of a small child asleep.

### 2026-12-24 [It moved on battery power alone](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

With two lithium-ion cells as its belly, the arm was teleoperated by a person for 60 seconds. There were 0 communication errors. Heavy objects and long runs have not been tried yet.

### 2026-12-18 [A loud sound stops it for a moment](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#the-startle-reflex-a-clap-freezes-the-arm-for-a-moment)

We added a startle reflex (the brainstem): clap, and the arm freezes.

### 2026-12-08 [A second AI carried a potato chip too](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#smoothing-jumps-in-the-target-superposition)

The second AI, SmolVLA, succeeded in 4 of 11 tries.

### 2026-09-28 [A trained AI carried a potato chip for the first time](https://www.youtube.com/watch?v=skqLuFOSNOQ)

The AI, ACT, trained on 48 human demonstrations, placed the chip on the plate in about 30 seconds. That day it succeeded in 3 of 5 tries. It crushed another chip in its grip.

### 2026-09-24 It began to follow a human hand

Move the arm in your hand, and the other arm moves the same way. This made it possible to record demonstrations. With the spinal reflex and the cerebellum at work, of course.

### 2026-08-27 [We added a cerebellum](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#cerebellum-anticipation-learned-online-on-the-igpu)

It learns from its own error while moving, and cancels loads such as the weight of the arm ahead of time.

### 2026-08-19 [We added a spinal reflex](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#reflex-the-impedance-control-daemon)

When the arm hits something, it yields instead of pushing through. It decides its force anew 400 times a second.

## Related projects

- [KUCHIGENKA](https://github.com/s-tory/kuchigenka/blob/main/README_EN.md): has several (frontier) AIs hold a round-table discussion on a theme you give them.
- [Patent Free Ideas](https://github.com/s-tory/patent-free-ideas): publishes ideas that could become patents first, so that anyone can use them.
