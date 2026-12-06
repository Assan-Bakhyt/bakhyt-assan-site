# TSIS #01 — набор скиллов для Claude Code

## Что внутри

```
.claude/skills/            9 своих скиллов под ТСИС
  site-concept/            уникальная концепция сайта (против шаблонности)
  signature-features/      3-4 интерактивные фишки
  trilingual-i18n/         KZ/RU/EN + скрипт проверки переводов
  privacy-guard/           приватность и правдивость + скрипт-сканер
  tsis-requirements-design/ FR/NFR/US/AC, бэклог, sitemap, UML, дизайн-решения
  qa-traceability/         12+ тестов, трассировка AC → тест, безопасность
  agentic-review/          ревью агентом: 3 принятых / 1 исправленный / 1 отклонённый
  infinityfree-deploy/     деплой, HTTPS, тег релиза, 04_Demo.txt
  ai-evidence-log/         журнал AI-диалогов для 03_AI_Evidence.pdf
install-skills.sh          установка скиллов с skills.sh
AGENTS.md                  обязательный файл-инструкция для агента (Task 4)
CLAUDE.md                  подключает AGENTS.md для Claude Code
START_PROMPT.md            готовые первые промпты
```

## Скиллы с skills.sh (ставит install-skills.sh)

| Скилл | Репозиторий | Для чего |
|---|---|---|
| frontend-design | anthropics/skills | качество дизайна, «не шаблон» |
| webapp-testing | anthropics/skills | Playwright: тесты и скриншоты |
| web-design-guidelines | vercel-labs/agent-skills | аудит UI и доступности |
| animate, find-animation-opportunities, review-animations | emilkowalski/skills | анимации с хорошим вкусом |
| break-ui | emilkowalski/skills | стресс-тест вёрстки (длинный и нелатинский текст) |
| code-review | mattpocock/skills | второй ревьюер для Task 7 (по желанию) |

## Запуск за 5 минут

1. Создай папку проекта, распакуй туда архив, сделай `git init`.
2. Проверь Node: `node -v`, нужна версия 22.20 или новее.
3. Установи внешние скиллы: `bash install-skills.sh` (в PowerShell выполни строки `npx ...` по одной).
4. Открой Claude Code в этой папке, напиши `/skills` и проверь, что скиллы видны.
5. Заполни данные в `START_PROMPT.md` и отправь промпт 1.
6. После каждого шага делай коммит и `/export` диалога в `docs/ai-transcripts/`.

В `AGENTS.md` замени `<Full Name>` на своё имя.
