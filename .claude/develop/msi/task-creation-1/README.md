# Подбор стиля по референсу: «декора-лист» (task-creation-1)

Задача Павла от 10.11.2026: по картинке [image.png](image.png) подобрать модель, LoRA, настройки
и промпт так, чтобы получать максимально похожий результат по технике, стилистике, детализации
и подбору деталей. Итог — задача в Mila Draw AI с финальными комбинациями: Павел смотрит и
добавляет понравившееся в галерею.

Оценки ниже — предварительные, мои; что считать удачным, решает Павел.

## Что в референсе

Файл 768×1152, метаданных генерации в нём нет — параметры подбирались с нуля.

- **Раскладка.** Лист персонажа: два крупных портрета слева (обрезаны краями кадра, перекрывают
  друг друга) и фигура в полный рост справа. Белый фон, у каждой фигуры толстая белая
  «стикерная» обводка, вокруг — каракули маркером: сердечки и звёзды.
- **Техника.** Рыхлая цифровая гуашь: видимые мазки и плоские пятна краски на одежде, тонкий
  тёмно-коричневый неровный контур, белые блики мазком на волосах.
- **Лица.** Полуреализм: узкие глаза с тяжёлыми веками, густые ресницы, розовые тени, широкая
  полоса румянца через щёки и нос с белыми точками, полные блестящие губы, тёплая бежевая кожа.
- **Палитра.** Пастель: мягкий светло-зелёный и «жвачно»-розовый.
- **Детали.** Декора / харадзюку: шипованный ошейник с цепью и кольцом-сердцем, заколки,
  вязаный кардиган, кружевной топ, джинсовые шорты, гетры, платформы, сумка-лягушка.

## Итог: четыре комбинации

Размер везде 832×1216, настройки модели стандартные, заготовка «Без шаблона».

| | Модель | LoRA | Настройки | Что даёт | Время |
| --- | --- | --- | --- | --- | --- |
| **A** | Krea 2 Turbo | Masterpiece 1,0 + Melancholy 0,6 | 8 шагов, CFG 1, euler / simple | Плотная гуашь, смелые пятна, насыщенная пастель; лица полуреалистичнее, чем у B, сильный румянец с точками. Ближе всех к референсу по технике. | ≈ 30–45 с |
| **B** | Krea 2 Turbo | Masterpiece 1,0 | те же | Та же гуашь, но мягче и «аниме»: глаза крупнее, чаще получается косая чёлка. | ≈ 30–40 с |
| **C** | FLUX 3 Klein | нет | 16 шагов, CFG 1, euler / simple | Ближе всех к референсу по лицам и волосам: тяжёлые веки, полные губы, растрёпанные пряди. Линия тоньше, краска прозрачнее, фигуры мельче. | ≈ 10–18 с |
| **D** | Krea 2 Turbo | NIJISIS 0,6 + Masterpiece 1,0 | как у A | «Niji»-вариант: глянцевее, с тенями на веках, лица аниме. | ≈ 40 с |

Чего не удалось добиться ни одной комбинацией: у Krea глаза остаются крупнее и круглее, чем в
референсе; у FLUX гуашь менее плотная и контур тоньше. То есть A берёт технику, C — лица.

## Промпт: два абзаца

У Krea 2 и FLUX стиль задаётся в основном текстом, LoRA только доводят. Поэтому промпт собран
из двух абзацев: первый — **кто и в чём** (его меняем), второй — **как нарисовано** (его
оставляем).

Первый абзац начинается с раскладки листа: `Character design sheet of one young woman in …
fashion, shown three times on a plain white background: two large close-up portraits on the left
(…) and a full-body standing figure on the right.` Дальше — волосы, глаза, одежда.

Во втором абзаце под нового персонажа меняются только два места: палитра и каракули вокруг.

**Стилевой абзац для Krea 2 (комбинации A, B, D):**

```
Each figure has a thick white sticker outline; hand-drawn <КАРАКУЛИ: цвета и мотивы> are scribbled around. The portraits are large and cropped by the edges of the picture, the figures overlap like a collage of stickers. Loose painterly digital gouache illustration, like a hand-painted fashion sketch: rough visible brush strokes and flat paint dabs on the clothes, thin dark-brown sketchy linework, soft painted shading, messy wispy hair strands with white paint highlights. The faces are painted semi-realistically, like fashion portraits: eyes of natural human size, narrow and hooded, half closed with a sleepy sultry look, thick dark lashes, shimmering pink eyeshadow, a wide band of strong pink blush with a few tiny white dots across the cheeks and the nose, a small realistic nose with a pink tip, very full plump glossy pink lips, slightly parted, light tan skin. Pastel palette of <ЦВЕТ 1> and <ЦВЕТ 2>, flat lighting, pure white background, hand-painted texture.
```

**Стилевой абзац для FLUX 3 Klein (комбинация C):**

```
Each figure has a thick white sticker outline; hand-drawn <КАРАКУЛИ: цвета и мотивы> are scribbled around. The two portraits are very large, fill the left half of the picture and are cropped by its edges, the figures overlap like a collage of stickers. Loose painterly digital gouache illustration, like a hand-painted fashion sketch: thick opaque paint in bold flat shapes, rough visible brush strokes and paint dabs on the clothes, confident dark-brown brush outlines of uneven width, soft painted shading, messy wispy hair strands with white paint highlights. The faces are painted semi-realistically, like fashion portraits: eyes of natural human size, narrow and hooded, half closed with a sleepy sultry look, thick dark lashes, shimmering pink eyeshadow, a wide band of strong pink blush with tiny white dots across the cheeks and the nose, a small realistic nose with a pink tip, very full plump glossy pink lips, slightly parted, pale light-beige skin with a matte finish. Pastel palette of <ЦВЕТ 1> and <ЦВЕТ 2>, flat lighting, pure white background, matte flat gouache paint, hand-painted texture.
```

Примеры подстановок: для референса — `pistachio green and bubblegum pink` (у FLUX `soft light
green and bubblegum pink`) и `pink and green hearts and stars`; для проверочного персонажа —
`lavender, black and soft pink` и `purple and black bats, crescent moons and stars`.

**Полный промпт референса для Krea 2:**

```
Character design sheet of one young woman in decora harajuku fashion, shown three times on a plain white background: two large close-up portraits on the left (in the upper one she waves an open hand in a pistachio-green fingerless glove, in the lower one she presses both hands with long pistachio-green nails to her blushing cheeks) and a full-body standing figure on the right. She has messy pastel pistachio-green hair with dark roots, long wispy side-swept bangs falling over one eye, two messy black buns on top of her head and pink geometric hair clips; sleepy hazel-brown eyes. She wears a black spiked collar with a silver chain and a heart-shaped ring, an oversized pink knitted cardigan slipping off her shoulders, a white lace-trimmed camisole crop top with a pink and green heart print, light-blue frayed denim shorts with a pink belt and chain, pistachio-green ribbed thigh-high socks with garter straps, white fluffy leg warmers, chunky pistachio-green and pink frog platform sandals, and a pistachio-green frog shoulder bag.

Each figure has a thick white sticker outline; hand-drawn pink and green hearts and stars are scribbled around. The portraits are large and cropped by the edges of the picture, the figures overlap like a collage of stickers. Loose painterly digital gouache illustration, like a hand-painted fashion sketch: rough visible brush strokes and flat paint dabs on the clothes, thin dark-brown sketchy linework, soft painted shading, messy wispy hair strands with white paint highlights. The faces are painted semi-realistically, like fashion portraits: eyes of natural human size, narrow and hooded, half closed with a sleepy sultry look, thick dark lashes, shimmering pink eyeshadow, a wide band of strong pink blush with a few tiny white dots across the cheeks and the nose, a small realistic nose with a pink tip, very full plump glossy pink lips, slightly parted, light tan skin. Pastel palette of pistachio green and bubblegum pink, flat lighting, pure white background, hand-painted texture.
```

## Как пользоваться в Mila Draw AI

Полная пошаговая инструкция — как придумать и довести своего персонажа в этом стиле, сделать
другие листы и новые позы — в [character-guide.md](character-guide.md). Здесь — короткая версия.

1. Открыть картинку в задаче «Стиль „декора-лист“: финальные комбинации (Claude)» → «Все
   параметры» → «Скопировать параметры».
2. В новой задаче — «Вставить параметры»: подставятся модель, LoRA с силой, размер, seed и
   промпт.
3. В промпте заменить первый абзац на своего персонажа, во втором поправить палитру и каракули.
   Seed очистить, чтобы получать разные варианты.

«Использовать как шаблон» из галереи переносит модель, LoRA и настройки, но промпт оставляет
пустым — а стиль здесь наполовину в тексте. После шаблона стилевой абзац нужно вставить из
этого файла (или из параметров картинки).

## Что выяснилось по ходу

Семь кругов подбора и проверка переноса на другого персонажа, 61 черновик — все лежат в задаче «Подбор стиля — черновики (Claude)».

- **Модели на тегах не подошли.** WAI-Illustrious и Anima (Turbo, Aesthetic), в том числе с LoRA
  Niji semi-realism, EOP, 748cm, ATNR, GENESIS, дают обычное аниме и не держат раскладку листа.
  Krea 2 и FLUX понимают описание раскладки словами и попадают в неё с первого раза.
- **Техника — словами.** Главный сдвиг дал не LoRA, а подробное описание: «loose painterly
  digital gouache…, rough visible brush strokes and flat paint dabs…, thin dark-brown sketchy
  linework».
- **Названия цветов модели понимают по-разному.** У Krea `sage green` — оливковый, `mint` и
  `light green` — бирюзовый, `yellow-green` — жёлтый; в оттенок референса попадает `pistachio
  green`. У FLUX тот же оттенок даёт `soft light green`.
- **Отрицания не работают.** `not big anime eyes` глаза не уменьшило; помогло утвердительное
  `eyes of natural human size, narrow and hooded`.
- **LoRA для Krea 2.** Masterpiece 1,0 — румянец, блеск, проработка; Melancholy 0,6 — реализм в
  лицах (0,9 уже даёт серый фон и фотографичность); NIJISIS 0,6 — глянец Niji. NIJISIS 0,8 +
  Masterpiece 1,5 пережигают: серый фон, гримасы. Mrpopo делает картинку чище и «аниме» — мимо.
- **Шаги и сэмплер** у Krea 2 (8 → 12 шагов, er_sde) заметной разницы не дали; 1024×1536 тоже.
- **FLUX**: кожа по умолчанию загорелая и глянцевая — лечится словами `pale light-beige skin
  with a matte finish`, `matte flat gouache paint`.

## Сбой памяти ComfyUI (10.11, 23:55)

Во время третьего круга генерация зависла на «шаг 6 из 8». Причина: ComfyUI держит в памяти
каждую копию модели с новым набором LoRA. После пяти моделей и десятка комбинаций процесс занял
≈ 18 ГБ выделенной памяти при пределе системы 23 ГБ, очередная подгрузка весов Krea 2 упала с
CUDA out of memory, а следом упал рабочий поток ComfyUI — сайт об ошибке не узнал и ждал
дальше. Помог перезапуск `studio restart`.

Лечится без перезапуска: `POST http://127.0.0.1:8188/free` с телом `{"unload_models": true,
"free_memory": true}` сбрасывает память с 18 до 4,5 ГБ. В подборе я вызывал его перед каждой
пачкой, сбой не повторялся. В самом Mila Draw AI этого пока нет — см. «Что дальше».

## Что дальше (не сделано, на решение Павла)

- Mila Draw AI: освобождать память ComfyUI при смене модели или набора LoRA и помечать задание
  ошибкой, если ComfyUI молчит несколько минут, — иначе тот же сбой рано или поздно поймает Мила.
- «Использовать как шаблон» для моделей на тексте: переносить и стилевой абзац промпта.
- Если нужна ещё большая точность по лицам на Krea 2 — обучить LoRA на картинках этого стиля.
