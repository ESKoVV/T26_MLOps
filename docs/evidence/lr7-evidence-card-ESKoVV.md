# Evidence card ЛР7 — Еськов Владимир

- Студент: Еськов Владимир Сергеевич, группа Т.МО41, команда team-3, GitHub @ESKoVV
- Роль в ЛР7: контракт сервиса предсказаний; ЛР6 посвящена контейнеризации
- Issue: https://github.com/ESKoVV/T26_MLOps/issues/11
- Pull request: https://github.com/ESKoVV/T26_MLOps/pull/12
- Контрольная версия: tag [lr7-v1](https://github.com/ESKoVV/T26_MLOps/tree/lr7-v1), commit `c5212e4`

## Личный вклад

1. Строгий `X-Request-ID` (`[A-Za-z0-9._:-]{1,128}`), иначе UUID.
2. Необработанная ошибка отдавала текст без `request_id` → 500 `ErrorResponse`.
3. Contract tests, OpenAPI и HTTP smoke 4/4, таблица совместимости.

## Инженерное решение

Request ID — непрозрачный короткий токен: он попадает в логи и заголовки.

## Риск или ошибка

Stack trace или PII в ответе; ловит `test_internal_error_returns_500_without_stack_trace`.

## Воспроизведение

`python scripts/api_contract_smoke.py --base-url http://127.0.0.1:8080 --output reports/api/lr7-contract-smoke.json`

Проверка 14.12.2026 выполнена из отдельного checkout тега. Пройдены 14 тестов файла `tests/test_api_contract.py` и все четыре сценария реального HTTP-сервиса. Для корректного запроса получен HTTP 200, для ошибок входных данных проверены ответы 422 и request ID. [Схема OpenAPI](https://github.com/ESKoVV/T26_MLOps/blob/lr7-v1/reports/openapi/lr7-openapi.json).

Образ ЛР7 собран из исходников тега с локальным зеркалом Python-пакетов. Image ID — `sha256:3e7f661e4b50e513afdffdd9d74d46c5196d79bf6e98aa6c3a308a98a37e18ad`. В стадии сборки прошли 45 тестов. После запуска контейнера проверены HTTP 200 и три ответа 422. [Протокол образа и HTTP-сценариев](../../reports/skif/lr7-api.json).

## Review

Нужно review участника, который не является автором (@Babidjon1337, @HollowInsideBro или @KavaleristovaSofia).

## Использование ИИ

Claude Code (Anthropic) по поручению студента: код, тесты, запуски и документы этой ЛР. Проверено запуском: `ruff check .`, `pytest -q`, CI run по ссылке, команды воспроизведения ниже; числа в карточке взяты из сохранённых отчётов, а не написаны вручную. Перед защитой студент сам повторяет команды воспроизведения и разбирает diff.

## Распределение командного вклада

[Доли всех участников по ЛР7](lr7-evidence-card.md#распределение-командного-вклада):
Еськов — 25%, Борисовский — 25%, Кавалеристова — 25%, Буланов — 25%, Потапов — 0%.
