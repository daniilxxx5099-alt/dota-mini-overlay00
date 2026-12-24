# Dota 2 Mini Overlay — Windows EXE через GitHub

## Сборка EXE
1. Загрузи **содержимое** этой папки в корень репозитория GitHub.
2. Обязательно сохрани путь `.github/workflows/build.yml`.
3. Сделай commit в ветку `main`.
4. Открой вкладку **Actions**, выбери успешный запуск **Build Windows EXE**.
5. Внизу страницы запуска скачай Artifact `Dota2MiniOverlay-Windows`, распакуй ZIP и запусти `Dota2MiniOverlay.exe`.

## Настройка Dota 2 Game State Integration
Скопируй файл `gsi-config/gamestate_integration_dota2_mini_overlay.cfg` в папку:
`...\dota 2 beta\game\dota\cfg\gamestate_integration\`

В параметрах запуска Dota 2 в Steam добавь:
`-gamestateintegration`

Приложение слушает GSI на `http://127.0.0.1:53000/`.

## Важно
Это ранний прототип отдельного окна поверх игры. Он показывает имя героя, полученное от Dota 2; это не встроенная панель внутри игрового рендера и пока не содержит базы позиций, сборок или гайдов.
