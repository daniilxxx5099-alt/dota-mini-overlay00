# Dota 2 Mini Overlay — Windows EXE через GitHub

1. Создай на GitHub новый репозиторий, например `dota2-mini-overlay`.
2. Загрузи все файлы из архива, включая скрытую папку `.github`. Workflow должен лежать по пути `.github/workflows/build.yml`.
3. Сделай commit в ветку `main`. GitHub Actions автоматически соберёт приложение.
4. Открой вкладку Actions → успешный запуск Build Windows EXE → Artifacts.
5. Скачай `Dota2MiniOverlay-Windows`, распакуй и запусти `Dota2MiniOverlay.exe`.

Конфигурацию GSI из `gsi-config` скопируй в:
`...\dota 2 beta\game\dota\cfg\gamestate_integration\`

Параметр запуска Dota 2 в Steam: `-gamestateintegration`.

Это прототип отдельного окна поверх игры, не встроенная панель внутри рендера Dota 2.
