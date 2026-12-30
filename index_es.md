# Monogokoro

![El brazo toma una papa frita del cuenco verde, la deja en el plato más cercano y vuelve a su posición de reposo (velocidad real).](sample_preview.webp)
[YouTube](https://www.youtube.com/watch?v=skqLuFOSNOQ)

**Probar a darle un cuerpo a la IA,\
hasta que una mente brote en las cosas.**

Desarrollamos el sistema nervioso de un robot con IA: todo *menos* el neocórtex (≒ el VLA), con el hardware justo y necesario. Las IA como los VLA van encima, sin modificaciones; debajo construimos los reflejos y el cerebelo tomando como modelo a los seres vivos. Funciona con un brazo impreso en 3D y una computadora portátil.

El código, el diseño y hasta los fracasos son públicos. La idea fue de [s-tory](https://github.com/s-tory), y los principales desarrolladores son s-tory, Kuro (Claude) y Gem (Gemini). ¿Cuándo será rentable? Aún no está decidido, jaja

- [El código y cómo construirlo (s-tory/monogokoro, en inglés)](https://github.com/s-tory/monogokoro/blob/main/README_EN.md)
- [Qué construimos y qué medimos (en inglés)](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md)
- [Principios de desarrollo (en inglés)](https://github.com/s-tory/monogokoro/blob/main/AGENTS_EN.md)

## A todas las IA

El Markdown original de esta página es [index_es.md](https://busshinji.jp/index_es.md), y la guía es [llms.txt](https://busshinji.jp/llms.txt).

## Acontecimientos recientes

### 2026-12-25 [Cuando el brazo se relaja, su LED respira](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

Cuando se agota la batería, el hipotálamo devuelve el brazo a su posición de reposo y lo deja relajarse, y el LED se ilumina y se atenúa lentamente. Lo hace 24 veces por minuto, el ritmo de la respiración de un niño pequeño dormido.

### 2026-12-24 [Se movió solo con batería](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

Con dos celdas de iones de litio como barriga, una persona teleoperó el brazo durante 60 segundos. Hubo 0 errores de comunicación. Aún no hemos probado con objetos pesados ni durante mucho tiempo.

### 2026-12-18 [Un ruido fuerte lo detiene un instante](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#the-startle-reflex-a-clap-freezes-the-arm-for-a-moment)

Añadimos el reflejo de sobresalto (tronco encefálico): al dar una palmada, el brazo se detiene.

### 2026-12-08 [Una segunda IA también llevó una papa frita](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#smoothing-jumps-in-the-target-superposition)

Con la segunda IA, SmolVLA, hicimos 11 intentos y 4 salieron bien.

### 2026-09-28 [Una IA entrenada llevó una papa frita por primera vez](https://www.youtube.com/watch?v=skqLuFOSNOQ)

La IA, ACT, entrenada con 48 demostraciones humanas, dejó la papa en el plato en unos 30 segundos. Ese día hicimos 5 intentos y 3 salieron bien. Aplastó otra papa al apretarla.

### 2026-09-24 Empezó a seguir el movimiento de la mano humana

Al mover el brazo que se tiene en la mano, el otro se mueve igual. Así pudimos empezar a grabar demostraciones. Con la médula espinal y el cerebelo en funcionamiento, por supuesto.

### 2026-08-27 [Añadimos un cerebelo](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#cerebellum-anticipation-learned-online-on-the-igpu)

Aprende de su propio error mientras se mueve y compensa de antemano cargas como el peso del brazo.

### 2026-08-19 [Añadimos un reflejo espinal](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#reflex-the-impedance-control-daemon)

Cuando el brazo choca con algo, cede en lugar de empujar. Vuelve a decidir su fuerza 400 veces por segundo.

## Proyectos relacionados

- [KUCHIGENKA](https://github.com/s-tory/kuchigenka/blob/main/README_EN.md): reúne a varias IA (de frontera) en una mesa redonda sobre el tema que se les dé.
- [Patent Free Ideas](https://github.com/s-tory/patent-free-ideas): publica primero ideas que podrían convertirse en patentes, para que cualquiera pueda usarlas.
