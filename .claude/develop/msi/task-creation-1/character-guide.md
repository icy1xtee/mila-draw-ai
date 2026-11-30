# Свой персонаж в стиле «декора-лист»: инструкция

Как в Mila Draw AI придумать и довести своего персонажа в стиле референса
[image.png](image.png): лист с двумя портретами и фигурой, гуашь, стикерная обводка, каракули
вокруг. Инструкция опирается на генерации из задач «Стиль „декора-лист“: финальные комбинации
(Claude)» и «Подбор стиля — черновики (Claude)». Как подбирался сам стиль — в
[README.md](README.md).

Всё, что здесь написано как шаг, проверено генерацией 10–11.11.2026. Оценки «похоже / не
похоже» — мои, предварительные.

## Коротко

1. Выбрать комбинацию (модель + LoRA) — раздел 1.
2. Скопировать параметры готовой картинки и вставить в новую задачу — раздел 2.
3. Заменить первый абзац промпта на описание своего персонажа — раздел 3.
4. Во втором абзаце поправить палитру и каракули — раздел 4.
5. Нарисовать 3–4 варианта, выбрать, довести по одному изменению за раз — разделы 5 и 6.
6. Тем же описанием сделать другие листы (эмоции, вид с трёх сторон) и новые позы — разделы 7
   и 8.

Одна картинка — 30–45 секунд на Krea 2, 10–30 секунд на FLUX.

## 1. Выбрать комбинацию

| | Модель | LoRA | Когда брать |
| --- | --- | --- | --- |
| **A** | Krea 2 Turbo | Masterpiece 1,0 + Melancholy 0,6 | По умолчанию. Плотная гуашь, лица полуреалистичные, сильный румянец. |
| **B** | Krea 2 Turbo | Masterpiece 1,0 | Нужно мягче и ближе к аниме, или у A сереет фон. |
| **C** | FLUX 3 Klein | нет | Важнее всего лицо: тяжёлые веки, полные губы. Рисует втрое быстрее, но краска прозрачнее. |
| **D** | Krea 2 Turbo | NIJISIS 0,6 + Masterpiece 1,0 | Нужен глянец в духе Niji. |

Размер 832×1216, настройки моделей стандартные, заготовка «Без шаблона». Сильнее LoRA не
ставить: NIJISIS 0,8 + Masterpiece 1,5 дают серый фон и гримасы, Melancholy 0,9 — серый фон и
фотографичность.

## 2. Перенести параметры в новую задачу

1. Открыть задачу «Стиль „декора-лист“: финальные комбинации (Claude)», в ней — картинку нужной
   комбинации. Комбинацию видно в «Все параметры» по строке LoRA.
2. «Все параметры» → «Скопировать параметры».
3. На главной «+» — новая задача. В ней «Вставить параметры» → вставить текст → «Применить».
4. Проверить под промптом строку «Перенесено»: модель, LoRA с силой, размер, seed.
5. В настройках модели (шестерёнка) очистить seed и поставить «Сколько картинок» 3–4.

Промпт после вставки состоит из двух абзацев, разделённых пустой строкой. Первый — кто на
картинке, второй — как нарисовано. В конце второго стоят слова-ключи LoRA (`masterpiece, very
aesthetic, zidiusArt`) — их не трогать.

«Использовать как шаблон» из галереи для этого стиля не годится без доработки: он переносит
модель и LoRA, но промпт оставляет пустым, а стилевой абзац придётся вставлять вручную из
раздела 4.

## 3. Описать персонажа — первый абзац

Абзац пишется по-английски и состоит из трёх частей.

**Первое предложение — какой лист.** Для основного листа:

```
Character design sheet of one young woman in decora harajuku fashion, shown three times on a plain white background: two large close-up portraits on the left (in the upper one she waves an open hand in a pistachio-green fingerless glove, in the lower one she presses both hands with long pistachio-green nails to her blushing cheeks) and a full-body standing figure on the right.
```

Меняются три вещи: кто (`one young woman`), стиль одежды одним-двумя словами (`decora harajuku
fashion`) и что персонаж делает на каждом портрете — в скобках. Действия на портретах лучше
оставить: без них модель иногда рисует один портрет вместо двух.

**Второе — волосы и глаза.** `She has …; … eyes.`

**Третье — одежда сверху вниз.** `She wears …` — от шеи до обуви, в конце сумка или предмет в
руках.

Описание персонажа референса целиком (его же можно взять за образец длины):

```
She has messy pastel pistachio-green hair with dark roots, long wispy side-swept bangs falling over one eye, two messy black buns on top of her head and pink geometric hair clips; sleepy hazel-brown eyes. She wears a black spiked collar with a silver chain and a heart-shaped ring, an oversized pink knitted cardigan slipping off her shoulders, a white lace-trimmed camisole crop top with a pink and green heart print, light-blue frayed denim shorts with a pink belt and chain, pistachio-green ribbed thigh-high socks with garter straps, white fluffy leg warmers, chunky pistachio-green and pink frog platform sandals, and a pistachio-green frog shoulder bag.
```

Правила, которые подтвердились в подборе:

- **Вещь = цвет + материал + предмет.** `an oversized pink knitted cardigan`, `light-blue frayed
  denim shorts`. 8–10 вещей модель удерживает.
- **Одна сквозная деталь.** У референса это лягушка: сумка и сандалии. Повторяющийся мотив
  собирает образ.
- **Цвет называть так, как его понимает модель** — см. шпаргалку в конце. `mint` у Krea 2 —
  бирюза, а не мятный.
- **Без отрицаний.** `not big eyes` не работает. Писать, что должно быть: `narrow hooded eyes`.
- **Причёска — подробно.** Длина, чёлка, что на голове: `long wispy side-swept bangs falling
  over one eye, two messy black buns`.

**Если писать по-английски неудобно — ИИ-помощник.** Он переводит русское описание, но
заменяет весь промпт целиком, поэтому порядок такой:

1. Скопировать второй абзац промпта (стилевой) в буфер или взять из раздела 4.
2. В поле «ИИ-помощник» написать по-русски: сначала раскладку, потом персонажа. Пример,
   который проверен:

   > лист дизайна персонажа на белом фоне: два крупных портрета слева и фигура в полный рост
   > справа. Парень-скейтер в стиле гранж: растрёпанные рыжие волосы, веснушки, пирсинг в
   > брови, клетчатая фланелевая рубашка нараспашку поверх чёрной футболки с черепом, рваные
   > джинсы, потёртые кеды, скейтборд под мышкой, цепь на поясе

3. «Заполнить промпт». Помощник вернул:

   ```
   A character design sheet on a white background: two large portraits on the left and a full-length figure on the right. A grunge skater guy with messy red hair, freckles, an eyebrow piercing, an open plaid flannel shirt over a black t-shirt with a skull, ripped jeans, worn-out sneakers, a skateboard under his arm, a chain on his belt.
   ```

4. Поставить после него пустую строку и вставить стилевой абзац.

С этим промптом на комбинации A получился лист в нужной технике, с каракулями по теме, но с
двумя отличиями от задуманного. Портрет вышел один вместо двух: помощник пишет коротко и
действий на портретах не добавляет — чтобы портретов было два, дописать их в скобках, как в
первом предложении выше. И фон слегка посерел, а лицо стало реалистичнее, чем у девушек: так
у A бывает, лечится по таблице в разделе 6.

## 4. Настроить стилевой абзац — второй абзац

Абзац состоит из пяти частей. Под нового персонажа меняются первая и последняя, иногда
четвёртая.

| Часть | Что задаёт | Менять? |
| --- | --- | --- |
| Обводка и каракули | Белая стикерная обводка; что нарисовано маркером вокруг | **Каракули — да:** цвета и мотивы под персонажа |
| Раскладка | Крупные портреты, перекрытие «коллажем» | Только при другом типе листа — раздел 7 |
| Техника | Гуашь, мазки, тонкий коричневый контур, блики на волосах | Нет |
| Лица | Полуреализм, тяжёлые веки, румянец с точками, губы, кожа | Для мужского персонажа и другого тона кожи — да |
| Палитра | Два-три главных цвета | **Да** |

**Стилевой абзац для Krea 2 (комбинации A, B, D):**

```
Each figure has a thick white sticker outline; hand-drawn <КАРАКУЛИ: цвета и мотивы> are scribbled around. The portraits are large and cropped by the edges of the picture, the figures overlap like a collage of stickers. Loose painterly digital gouache illustration, like a hand-painted fashion sketch: rough visible brush strokes and flat paint dabs on the clothes, thin dark-brown sketchy linework, soft painted shading, messy wispy hair strands with white paint highlights. The faces are painted semi-realistically, like fashion portraits: eyes of natural human size, narrow and hooded, half closed with a sleepy sultry look, thick dark lashes, shimmering pink eyeshadow, a wide band of strong pink blush with a few tiny white dots across the cheeks and the nose, a small realistic nose with a pink tip, very full plump glossy pink lips, slightly parted, light tan skin. Pastel palette of <ЦВЕТ 1> and <ЦВЕТ 2>, flat lighting, pure white background, hand-painted texture.
```

**Стилевой абзац для FLUX 3 Klein (комбинация C):**

```
Each figure has a thick white sticker outline; hand-drawn <КАРАКУЛИ: цвета и мотивы> are scribbled around. The two portraits are very large, fill the left half of the picture and are cropped by its edges, the figures overlap like a collage of stickers. Loose painterly digital gouache illustration, like a hand-painted fashion sketch: thick opaque paint in bold flat shapes, rough visible brush strokes and paint dabs on the clothes, confident dark-brown brush outlines of uneven width, soft painted shading, messy wispy hair strands with white paint highlights. The faces are painted semi-realistically, like fashion portraits: eyes of natural human size, narrow and hooded, half closed with a sleepy sultry look, thick dark lashes, shimmering pink eyeshadow, a wide band of strong pink blush with tiny white dots across the cheeks and the nose, a small realistic nose with a pink tip, very full plump glossy pink lips, slightly parted, pale light-beige skin with a matte finish. Pastel palette of <ЦВЕТ 1> and <ЦВЕТ 2>, flat lighting, pure white background, matte flat gouache paint, hand-painted texture.
```

Проверенные подстановки:

| Персонаж | Палитра | Каракули |
| --- | --- | --- |
| Декора (референс), Krea 2 | `pistachio green and bubblegum pink` | `pink and green hearts and stars` |
| Декора (референс), FLUX | `soft light green and bubblegum pink` | `pink and green hearts and stars` |
| Пастель-готика | `lavender, black and soft pink` | `purple and black bats, crescent moons and stars` |
| Скейтер-гранж | `rust orange, faded teal and black` | `orange and teal lightning bolts, skulls and stars` |

**Лица для мужского персонажа.** В женском варианте есть розовые тени и блестящие полные
губы. Для парня блок лиц заменить на такой (проверено на скейтере):

```
The faces are painted semi-realistically, like fashion portraits: eyes of natural human size, narrow and hooded, half closed with a sleepy look, dark lashes, a wide band of pink blush with a few tiny white dots across the cheeks and the nose, a realistic nose with a pink tip, full lips, light tan skin.
```

**Тон кожи** — слова `light tan skin` в конце блока лиц (у FLUX `pale light-beige skin with a
matte finish`). У FLUX слова про матовость оставить: без них кожа выходит загорелой и
глянцевой.

## 5. Нарисовать и выбрать

1. «Нарисовать ×3» или «×4» со случайным seed.
2. Смотреть в таком порядке: раскладка (два портрета и фигура), лицо, цвет волос и одежды, на
   месте ли главные вещи.
3. Удачную картинку открыть → «Галерея». Её seed виден в «Все параметры» — пригодится в
   разделе 6.
4. Неудачные удалить корзиной в углу картинки.

Мелочи от картинки к картинке гуляют: число заколок, рисунок на топе, форма пряжек. Это
нормально для листа-поиска; закрепляется персонаж в разделах 7–9.

## 6. Довести

Правило одно: **менять по одной вещи за раз и на том же seed.** В настройках модели вписать
seed удачной картинки, поменять одно место в промпте или одну силу LoRA, нарисовать одну
картинку и сравнить. Когда правка подошла — seed снова очистить.

Что встречалось в подборе и чем лечилось:

| Что не так | Что сделать |
| --- | --- |
| Волосы или одежда не того оттенка | Заменить название цвета по шпаргалке в конце |
| Глаза крупные, «аниме» | Комбинация A вместо B и D; если мало — C |
| Нужна косая чёлка, а выходит ровная | Комбинация B: у A и D ровная чёлка получается чаще |
| Фон посерел | Melancholy снизить до 0,3 или убрать (комбинация B); NIJISIS не выше 0,6 |
| Гримасы, высунутый язык, «пережжённая» картинка | LoRA слишком сильные: Masterpiece не выше 1,0, NIJISIS не выше 0,6 |
| На щеках россыпь белых точек | В блоке лиц оставить `a few tiny white dots` или убрать слова про точки |
| Один портрет вместо двух | Дописать в первом предложении, что персонаж делает на каждом портрете |
| FLUX: фигуры мелкие, много пустого фона | В абзаце для FLUX должна быть фраза `The two portraits are very large, fill the left half of the picture…` |
| FLUX: кожа загорелая и блестит | В абзаце должны быть `pale light-beige skin with a matte finish` и `matte flat gouache paint` |
| Генерация стоит на одном шаге несколько минут | ComfyUI упал по памяти: `studio restart` в корне репо. Подробности — в [README.md](README.md) |

Шаги, сэмплер и размер крутить незачем: 12 шагов, er_sde и 1024×1536 на Krea 2 заметной
разницы не дали.

## 7. Другие листы того же персонажа

Персонаж держится на тексте: части `She has …` и `She wears …` переносятся в новый промпт
**дословно**, меняется только первое предложение и начало стилевого абзаца. Комбинация та же.

**Одна фигура в полный рост.** Первое предложение:

```
Full-body illustration of one young woman in decora harajuku fashion, standing on a plain white background, one hand on her hip.
```

Начало стилевого абзаца (вместо предложений про обводку и раскладку):

```
The figure has a thick white sticker outline; hand-drawn <КАРАКУЛИ: цвета и мотивы> are scribbled around.
```

**Лист эмоций.** Первое предложение:

```
Expression sheet of one young woman in decora harajuku fashion: six close-up portraits of the same face in two rows of three on a plain white background, each with a different emotion: a happy smile, laughing with closed eyes, an angry pout, crying with tears, a surprised open mouth, a sleepy yawn.
```

Начало стилевого абзаца:

```
Each portrait has a thick white sticker outline; hand-drawn <КАРАКУЛИ: цвета и мотивы> are scribbled between them.
```

**Вид с трёх сторон.** Первое предложение:

```
Character turnaround sheet of one young woman in decora harajuku fashion: three full-body standing figures side by side on a plain white background — front view, side view and back view of the same character in the same outfit.
```

Начало стилевого абзаца:

```
Each figure has a thick white sticker outline; hand-drawn <КАРАКУЛИ: цвета и мотивы> are scribbled around.
```

Что получилось на комбинации A с персонажем референса: одна фигура — как задумано; вид с
трёх сторон — спереди, сбоку и со спины в одном наряде; лист эмоций — шесть фигур с разными
выражениями, но по пояс и в рост, а не шесть лиц крупным планом. Список эмоций в первом
предложении можно менять.

## 8. Новые позы — FLUX с листом как референсом

Когда лист персонажа готов, новую позу проще всего получить через FLUX: он смотрит на лист и
рисует того же персонажа, причём сохраняет и технику — даже если лист сделан на Krea 2.

1. В задаче с листом открыть его → «Доработать». Лист прикрепится к следующей генерации.
2. «Что сделать» → «Свой промпт». Модель — FLUX 3 Klein.
3. Промпт, первый абзац:

   ```
   <ref_image_0> is a character reference sheet. Draw a completely new picture of this character: one single full-body figure, seen from the side, sitting on the floor and hugging her knees, with the same hair, face, outfit and accessories. Only one figure in the picture, new composition.
   ```

   Менять — позу: `seen from the side, sitting on the floor and hugging her knees`.
4. Пустая строка и стилевой абзац для FLUX с началом «одна фигура»:

   ```
   The figure has a thick white sticker outline; hand-drawn <КАРАКУЛИ: цвета и мотивы> are scribbled around. Loose painterly digital gouache illustration, like a hand-painted fashion sketch: thick opaque paint in bold flat shapes, rough visible brush strokes and paint dabs on the clothes, confident dark-brown brush outlines of uneven width, soft painted shading, messy wispy hair strands with white paint highlights. The faces are painted semi-realistically, like fashion portraits: eyes of natural human size, narrow and hooded, half closed with a sleepy sultry look, thick dark lashes, shimmering pink eyeshadow, a wide band of strong pink blush with a few tiny white dots across the cheeks and the nose, a small realistic nose with a pink tip, very full plump glossy pink lips, slightly parted, pale light-beige skin with a matte finish. Pastel palette of <ЦВЕТ 1> and <ЦВЕТ 2>, flat lighting, pure white background, matte flat gouache paint, hand-painted texture.
   ```

5. «Нарисовать». 25–30 секунд.

Референсом может быть и одиночная фигура из раздела 7. Тогда первый абзац короче:

```
The young woman from <ref_image_0> in a new pose: sitting on the floor and hugging her knees, seen from the side, full body, with the same hair, face, outfit and accessories, on a plain white background.
```

**Ловушка.** Формулировка `The same young woman as in <ref_image_0>, … sitting on the floor` с
листом в качестве референса не работает: FLUX возвращает тот же лист почти без изменений. Ему
нужно прямо сказать, что референс — это лист, а картинка нужна новая: `is a character
reference sheet`, `a completely new picture`, `only one figure`, `new composition`.

## 9. Закрепить персонажа

- **Паспорт персонажа** — это текст `She has … She wears …`. Сохранить его в файл: с ним и с
  той же комбинацией персонаж воспроизводится в любой раскладке. Seed при этом не важен.
- **Лучший лист — в галерею.** Он же служит референсом для новых поз (раздел 8).
- **Точное совпадение мелочей** (число заколок, рисунок на топе) текст не гарантирует. Ближе
  всего к нему — FLUX с листом как референсом. Если персонаж пойдёт в работу всерьёз, следующий
  шаг — обучить на его листах LoRA.

## Шпаргалка

**Названия цветов.** Подробно проверен только зелёный, но принцип общий: один и тот же цвет у
Krea 2 и FLUX называется по-разному, и оттенок надо проверять одной картинкой.

| Слово | Krea 2 | FLUX 3 Klein |
| --- | --- | --- |
| `pistachio green` | мягкий светло-зелёный — как в референсе | не проверялось |
| `soft light green`, `pastel light-green` | уходит в мяту и бирюзу | мягкий светло-зелёный — как в референсе |
| `sage green` | оливковый | приглушённый оливковый |
| `mint green` | бирюза, заодно бледнеет кожа | не проверялось |
| `pale yellow-green`, `light lime-green` | жёлто-зелёный, шартрез | жёлто-зелёный |
| `bubblegum pink` | насыщенный «жвачный» розовый | тот же, чуть мягче |
| `lavender` | чистый лавандовый | чистый лавандовый |

**Сила LoRA для Krea 2.** Masterpiece 1,0; Melancholy 0,3–0,6; NIJISIS до 0,6. Вместе не
больше двух.

**Что не проверено.** Собственный набросок Милы как референс для перевода в этот стиль;
увеличение готового листа (hires fix для Krea 2 и FLUX в Mila Draw AI не работает); персонажи
не людей — животные, роботы.
