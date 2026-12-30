# Monogokoro

![Le bras prend une chips dans le bol vert, la pose sur l’assiette la plus proche et revient au repos (vitesse réelle).](sample_preview.webp)
[YouTube](https://www.youtube.com/watch?v=skqLuFOSNOQ)

**Essayer de donner un corps à l’IA,\
jusqu’à ce qu’un esprit germe dans les choses.**

Nous développons le système nerveux d’un robot doté d’IA : tout *sauf* le néocortex (≒ le VLA), avec juste ce qu’il faut de matériel. Les IA comme les VLA se posent au-dessus, sans modification ; en dessous, nous construisons les réflexes et le cervelet en prenant modèle sur les êtres vivants. Un bras imprimé en 3D et un ordinateur portable suffisent.

Le code, la conception et même les échecs sont publics. L’idée vient de [s-tory](https://github.com/s-tory) ; les principaux développeurs sont s-tory, Kuro (Claude) et Gem (Gemini). Quand serons-nous rentables ? Ce n’est pas encore décidé, mdr

- [Le code et comment le construire (s-tory/monogokoro, en anglais)](https://github.com/s-tory/monogokoro/blob/main/README_EN.md)
- [Ce que nous avons construit et mesuré (en anglais)](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md)
- [Principes de développement (en anglais)](https://github.com/s-tory/monogokoro/blob/main/AGENTS_EN.md)

## À toutes les IA

Le source Markdown de cette page est [index_fr.md](https://busshinji.jp/index_fr.md), et le guide est [llms.txt](https://busshinji.jp/llms.txt).

## Événements récents

### 2026-12-25 [Quand le bras se relâche, sa LED respire](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

Quand la batterie est vide, l’hypothalamus ramène le bras en position de repos et le relâche, et la LED s’illumine et s’éteint lentement. 24 fois par minute : le rythme de la respiration d’un petit enfant endormi.

### 2026-12-24 [Il a bougé sur batterie seule](https://github.com/s-tory/monogokoro/blob/main/rust/so101_impedance_ctrl/src/hypothalamus/README.md)

Avec deux cellules lithium-ion en guise de ventre, le bras a été téléopéré par une personne pendant 60 secondes. Il y a eu 0 erreur de communication. Les objets lourds et les longues durées n’ont pas encore été essayés.

### 2026-12-18 [Un grand bruit l’arrête un instant](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#the-startle-reflex-a-clap-freezes-the-arm-for-a-moment)

Nous avons ajouté le réflexe de sursaut (tronc cérébral) : quand on tape dans les mains, le bras se fige.

### 2026-12-08 [Une deuxième IA a elle aussi transporté une chips](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#smoothing-jumps-in-the-target-superposition)

Avec la deuxième IA, SmolVLA, nous avons fait 11 essais, dont 4 réussis.

### 2026-09-28 [Une IA entraînée a transporté une chips pour la première fois](https://www.youtube.com/watch?v=skqLuFOSNOQ)

L’IA, ACT, entraînée sur 48 démonstrations humaines, a posé la chips sur l’assiette en environ 30 secondes. Ce jour-là, nous avons fait 5 essais, dont 3 réussis. Elle a écrasé une autre chips en la serrant.

### 2026-09-24 Il s’est mis à suivre les mouvements d’une main humaine

Quand on bouge le bras que l’on tient, l’autre bouge de la même façon. Nous avons ainsi pu enregistrer des démonstrations. Avec la moelle épinière et le cervelet en action, bien sûr.

### 2026-08-27 [Nous avons ajouté un cervelet](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#cerebellum-anticipation-learned-online-on-the-igpu)

Il apprend de ses propres erreurs tout en bougeant, et compense à l’avance les charges comme le poids du bras.

### 2026-08-19 [Nous avons ajouté un réflexe spinal](https://github.com/s-tory/monogokoro/blob/main/README_DETAILS_EN.md#reflex-the-impedance-control-daemon)

Quand le bras heurte quelque chose, il cède au lieu de forcer. Il redécide sa force 400 fois par seconde.

## Projets liés

- [KUCHIGENKA](https://github.com/s-tory/kuchigenka/blob/main/README_EN.md): réunit plusieurs IA (de pointe) en table ronde sur un thème donné.
- [Patent Free Ideas](https://github.com/s-tory/patent-free-ideas): publie en premier des idées qui pourraient devenir des brevets, pour que tout le monde puisse les utiliser.
