# СКИФ ЛР9. Обучение на признаках из Feast

Команда team-3, Т.МО41, Еськов Владимир. [Определения Feast](../../labs/skif09/feature_repo) задают сущность перевозчика и представление `carrier_daily`. Доля задержанных рейсов и число рейсов рассчитываются за предыдущий день. Временная метка источника — момент доступности агрегата, 06:00 UTC следующего дня. Это исключает доступ к ещё не опубликованной статистике.

В Feast 0.67.0 выполнены `apply` и `materialize`. В SQLite проверены значения для всех 12 перевозчиков. Для обучения метод `get_historical_features` получил признаки из файлового offline store для 1 274 уникальных сочетаний перевозчика и часа. После соединения с метками сохранены все 8 930 рейсов. Оба признака для каждой строки совпали с независимым соединением по времени доступности и TTL. Разбиение по датам дало 4 822 / 1 557 / 2 551 рейс. ROC AUC модели — 0,5513 на валидации и 0,5239 на тесте. [Протокол и SHA256 модели](../../reports/skif/lr9-feast.json)

## Воспроизведение

Из корня репозитория в отдельном окружении Python 3.12 с `feast==0.67.0` и scikit-learn выполните команды ниже. Фрагмент BTS восстанавливается из DVC или из [архива сдачи](https://github.com/ESKoVV/T26_MLOps/releases/tag/skif-lr8-9-v1). В CSV с событиями хранятся метки задержки. Оба входных признака классификатора загружаются через Feast.

```bash
export PYTHONPATH="$PWD/src"
repo="$PWD/labs/skif09/feature_repo"
python scripts/build_feature_history.py data/bts/atl_2026.csv data/features/bts --event-start 2026-02-17 --event-end 2026-02-27
python scripts/prepare_feast_source.py data/features/bts/history.csv "$repo/data/history.parquet"
(cd "$repo" && feast apply && feast materialize 2026-01-01T00:00:00 2026-03-02T00:00:00)
python -m mlops_flight_delay.train --data data/features/bts/entities.csv --feast-repo "$repo" --model models/feast-carriers.joblib
```
