# Подбор по референсу IMG_7630

Источник — локальный рисунок Милы `content/reference/mila-lora/IMG_7630.PNG`, 1523×2048.
Подбор ведётся на WAI-Illustrious v17 со «Стилем Милы v1» (чекпойнт LoRA на 210 шагах).

Первый и второй раунды включали img2img с прикреплённым оригиналом. В отдельной
пользовательской задаче `fdsdsf` после копирования настроек получился режим
`text`: картинка не перенеслась, поэтому сравнивались разные режимы. Для
переносимого рецепта нужен третий раунд в режиме «Без шаблона» с пустыми вложениями.

- **Раскладка.** Одна героиня в диагональной парящей позе, колени крупным планом,
  лицо в верхней левой части кадра.
- **Лицо и костюм.** Длинные серебристо-лиловые волосы, розовые глаза, светлый
  корсет, синий бант, тёмные перчатки и фиолетовые высокие сапоги.
- **Свет и техника.** Чистый тонкий контур, мягкие лиловые тени, глянцевые блики.
  Тёмно-синий звёздный фон, фиолетовые кристаллы и розовое кольцо вокруг чёрной сферы.

## Сравнение

[Черновики](http://127.0.0.1:8000/#/t/2026-11-30-img-7630-wai-and-mila-style-draft) ·
[Финальная задача](http://127.0.0.1:8000/#/t/2026-11-30-img-7630-wai-and-mila-style-final)

Оценки 1–5 выставлены по сходству с исходником. «Чистота» учитывает
читаемость рук, контура и линий костюма.

| Режим и сила | Раскладка | Техника | Лицо | Палитра | Детали | Чистота | Наблюдение |
| --- | --- | --- | --- | --- | --- | --- | --- |
| По тексту, LoRA 0,8 | 2 | 3 | 2 | 3 | 2 | 4 | Чёрный корсет, бант на голове, светлый фон |
| По тексту, LoRA 1,0 | 2 | 3 | 2 | 3 | 2 | 4 | Сфера поднялась вверх, светлый фон и бант остались |
| img2img, LoRA 0,8, изменения 0,44 | 5 | 4 | 4 | 5 | 4 | 4 | Сфера у ладони, светлый корсет, крупное колено, сохранён синий бант |
| img2img, LoRA 0,8, изменения 0,59 | 4 | 4 | 3 | 4 | 3 | 4 | Сфера смещается, появляется бант в волосах |
| img2img, LoRA 1,0, изменения 0,59 | 4 | 4 | 3 | 4 | 3 | 4 | Усиливаются блики, сфера отрывается от руки |
| img2img, LoRA 0,8, изменения 0,36 | 5 | 5 | 4 | 5 | 5 | 4 | Ближайший вариант: грани кристаллов, положение сферы и линии корсета сохранились лучше |

На seed 7631 при 0,44 сохранились силуэт и сфера у руки. Грани кристалла стали
резче, а бант ушёл в бирюзу. Во всех трёх финалах сохранён полный рецепт.

## Рецепт первого раунда для img2img

1. Прикрепить исходный `IMG_7630.PNG`, выбрать WAI-Illustrious v17 и «Свой промпт».
2. Включить `illustrious/mila-style-v1-210.safetensors` на **0,8**. Триггер
   `mila_render_style` приложение добавляет автоматически. Теги качества выключены.
3. **Сила изменений 0,36** для максимального сходства, 28 шагов, CFG 6,
   `euler_ancestral` / `normal`.
   Размер img2img по исходнику — 832×1152. Hires fix выключен.
4. Лучший по сходству seed — **7630**. Для более заметной перерисовки — сила
   изменений **0,44**, seed **7630** или **7631**.

Положительный промпт:

```text
1girl, adult woman, solo, fantasy sorceress, very long silver lavender hair, pink eyes, looking at viewer, parted lips, white and pale lilac off-shoulder corset dress, structured bodice, blue ribbon bow, black choker, elbow gloves, purple thighhigh boots, reclining in midair, tilted composition, foreshortening, bent knees in foreground, outstretched left hand, black orb with glowing pink ring, dark navy starfield, jagged violet crystal shards, magenta rim light, soft lilac cel shading, fine lineart, glossy highlights, anime illustration
```

Негатив:

```text
worst quality, low quality, blurry, extra fingers, extra limbs, duplicate, text, watermark
```

## Второй раунд

[Задача с пятью пробами](http://127.0.0.1:8000/#/t/2026-11-30-img-7630-wai-and-mila-style-refine).
Предыдущая задача с черновиками удалена пользователем. Сравнение сделано
с исходником и вариантом из первой финальной задачи на seed 7630,
LoRA 0,8 и силе изменений 0,36. Эти seed и сила изменений сохранены во всех новых пробах.

| Картинка в истории | Изменение | Итог |
| --- | --- | --- |
| 1 | LoRA 0,55 | Мягче лицо и свет, поза и корсет почти те же |
| 2 | LoRA 1,0 | Чуть ближе выражение лица и контраст, чем у прежней версии |
| 3 | LoRA 0,8 + Remacri ×1,5 | Чище линии волос и ткани, слегка меняется отделка сапога |
| 4 | LoRA 0,8 + уточнённый промпт | Сфера и бант остаются на своих местах, глаза ярче |
| 5 | LoRA 0,65 + уточнённый промпт + Remacri ×1,5 | Предпочтительный вариант в 1248×1728. Сохраняет позу, палитру и сферу. Бант и линии на кристалле отличаются от исходника |

Для максимального сходства в базовом размере — **вариант 2**. Для итогового
размера — **вариант 5**. У Remacri второй проход: сила 0,22, 16 шагов, CFG 4,5.

В уточнённом промпте использованы `small muted blue bow fastened to center of corset`,
`open gloved palm in foreground, small black orb just above palm, thin luminous pink ring around orb`,
`large dark faceted violet crystal behind her, thin purple facet edges` и
`subtle violet rim light`. Полные графы и промпты сохранены в истории задачи.

## Третий раунд — только промпт, без шаблона

[Финальная задача](http://127.0.0.1:8000/#/t/2026-11-30-img-7630-wai-mila-style-text-only-final) ·
[Ракурс и вес LoRA](http://127.0.0.1:8000/#/t/2026-11-30-img-7630-wai-mila-style-text-only-draft) ·
[Диагональная поза](http://127.0.0.1:8000/#/t/2026-11-30-img-7630-wai-mila-style-text-only-pose)

Референс использован для визуальной оценки. Все девять проб сделаны с
`mode: text`, `inputs: []`, `preset: null`. Пробы с низкой камерой часто
затемняли верх корсета и делали сферу слишком яркой. Акцент на наклонённой фигуре
и светлом лифе лучше удержал эти признаки. Точное положение сферы и рисунок
кристалла варьируются с seed.
Оба финала повторены в новой пустой задаче. Пиксели совпали с выбранными пробами,
а в сохранённых параметрах подтверждены `mode: text`, `inputs: []` и `preset: null`.

Общие настройки: WAI‑Illustrious v17, 832×1152, 28 шагов, CFG 6,
`euler_ancestral` / `normal`, теги качества и hires fix выключены.
Файл LoRA — `illustrious/mila-style-v1-210.safetensors`. Триггер добавляется автоматически.

| Вариант | LoRA | Seed | Визуальная оценка |
| --- | --- | --- | --- |
| A | 1,0 | 8412 | Ближе по цвету, лицу, светлому лифу и масштабу ближней ноги. Сфера вверху справа, вместо граней кристалла — световые дуги |
| B | 0,85 | 11801 | Ближе по фигуре слева, согнутому колену справа и наличию кристалла. Кристаллы светлее, сфера справа, местами появляется ореол |

Промпт A:

```text
(dutch angle:1.17), (extreme foreshortening:1.2), (from below:1.1), floating reclining diagonally, head in upper left, knees toward camera in lower right, knees cropped by right edge, dynamic perspective, upper thighs in foreground, 1girl, adult woman, solo, fantasy sorceress, very long silver hair, lavender shadows in hair, wispy side-swept bangs, crimson eyes, heavy eyelids, parted lips, looking at viewer, (white boned corset bodice:1.25), off shoulders, pale lavender fabric, small blue ribbon on bodice, black choker, long dark gloves, violet thighhigh boots, (open gloved palm in left foreground:1.13), small black orb just above palm, thin luminous magenta ring around the orb, (dark navy starfield:1.15), large dark translucent violet crystal behind her, sharp purple facet edges, tiny stars, soft lilac shading, thin clean lineart, glossy hair highlights
```

Промпт B:

```text
1girl, adult woman, solo, (reclining sideways:1.25), (diagonal composition:1.2), tilted head, leaning back, upper body to the left, foreshortened legs to the right, bent knees, cowboy shot, (white bustier:1.25), white sweetheart neckline, pale lavender satin corset, small blue ribbon on chest, black choker, dark purple long gloves, violet thighhigh boots, very long silver lavender hair, side-swept bangs, pink eyes, half-closed eyes, lips parted, looking at viewer, (glowing black orb above an open palm:1.15), thin pink halo, (giant angular violet crystal behind the woman:1.2), dark starry background, deep navy shadows, thin purple edge highlights, fine lineart, soft cel shading
```

Негатив для обоих:

```text
worst quality, low quality, blurry, extra limbs, malformed hands, hair bow, bow on head, black corset, bright background, text, watermark
```
