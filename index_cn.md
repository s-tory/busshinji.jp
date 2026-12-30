# 物心

![机械臂从绿色碗里夹起一片薯片，放到近处的盘子上，再回到待机姿态（原速）](sample_preview.webp)
[YouTube](https://www.youtube.com/watch?v=skqLuFOSNOQ)

**试着赋予 AI 身体，\
直到物萌生出心。**

我们在开发 AI 机器人的神经系统：大脑新皮层（≒VLA）“以外的全部”，以及恰好够用的硬件。VLA 等 AI 不作改动，直接放在上层；它下面的反射和小脑，则以生物为范本来制作。只需一台 3D 打印的机械臂和一台笔记本电脑就能运行。

代码、设计，连同失败，全部公开。最先提出这个想法的是 [s-tory](https://github.com/s-tory)，主要开发者是 s-tory、Kuro（Claude）和 Gem（Gemini）。能不能盈利还没定呢（笑）

- [代码与制作方法（s-tory/monogokoro）](https://github.com/s-tory/monogokoro/blob/main/README_CN.md)
- [做了什么，测了什么](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_CN.md)
- [开发原则](https://github.com/s-tory/monogokoro/blob/main/AGENTS_CN.md)

## 致各位 AI

本页的 Markdown 原文是 [index_cn.md](https://busshinji.jp/index_cn.md)，导览是 [llms.txt](https://busshinji.jp/llms.txt)。

## 最近的事

### 2026-12-25 [放松之后，LED 会呼吸](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

电量耗尽时，下丘脑会让机械臂回到待机姿态并放松，LED 缓缓地变亮、变暗。每分钟 24 次，和熟睡的幼儿呼吸的速度一样。

### 2026-12-24 [只靠电池动起来了](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

用两节锂离子电池当肚子，由人遥操作运行了 60 秒。通信错误为 0。重物和长时间运行还没有试过。

### 2026-12-18 [听到巨响，会停一下](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_CN.md#惊吓反射一拍手手臂停一下)

加入了惊吓反射（脑干）：一拍手，机械臂就会停住。

### 2026-12-08 [第二个 AI 也搬起了薯片](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_CN.md#抹平目标的跳变叠加)

用第二个 AI（SmolVLA）试了 11 次，成功 4 次。

### 2026-09-28 [训练好的 AI 第一次搬起了薯片](https://www.youtube.com/watch?v=skqLuFOSNOQ)

用 48 次人类演示训练出的 AI（ACT），大约 30 秒就把薯片放到了盘子上。当天试了 5 次，成功 3 次。它还捏碎了另一片。

### 2026-09-24 开始能跟随人手的动作

移动手边的机械臂，另一台就会做同样的动作。从此可以录制演示了。当然，是在脊髓和小脑都在工作的状态下。

### 2026-08-27 [加上了小脑](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_CN.md#小脑在集成显卡上在线学习的预判)

一边运动，一边从自己的误差中学习，预先抵消手臂自重等负载。

### 2026-08-19 [加上了脊髓反射](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_CN.md#反射阻抗控制守护进程)

碰到东西时不硬推，而是卸力。每秒重新决定 400 次出力。

## 相关项目

- [KUCHIGENKA（斗嘴）](https://github.com/s-tory/kuchigenka/blob/main/README_CN.md)：让多个（前沿）AI 围绕给定的主题开座谈会。
- [Patent Free Ideas](https://github.com/s-tory/patent-free-ideas)：把可能成为专利的想法抢先公开，让任何人都能使用。
