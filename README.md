# octotechnology.dev

Сайт студии OctoTechnology (EN, UK, RU, SK). Статические страницы, GitHub Pages.

- Тексты: `content/<язык>.json`, стили: `style.css`
- Сборка: `python3 tools/build.py` (готовые html руками не править)
- Адреса сайтов Марка и Majstro: константы в начале `tools/build.py`

## Живые анимации

Осьминог и логотип: `bash tools/make_video.sh` пишет `assets/video/` (WebM и HEVC с прозрачностью), включает их `live.js`.
Марк: слои `assets/live/` и `content/mark-live.json` — копия позы host из `../mark/tools/live_cats.py`, движение в `style.css` (`.live-cat`).
