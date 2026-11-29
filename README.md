# Мій зал

Вебдодаток для тренувань у залі українською: програма на 2 дні, 146 вправ, журнал, таймер, офлайн-режим.
Дані зберігаються лише на пристрої користувача.

## Збирання
1. `git clone https://github.com/yuhonas/free-exercise-db` (фото та база вправ, Unlicense)
2. У `src/`: `EXDB=/шлях/до/free-exercise-db python3 mk.py` (потрібен Pillow) створить `data.json`
3. `python3 build.py`, потім скопіювати `src/web.html` у `index.html` в корені

Код інтерфейсу: `src/tpl.html`. Вправи та переклади: `src/ex.py`, `src/ex2.py`.
