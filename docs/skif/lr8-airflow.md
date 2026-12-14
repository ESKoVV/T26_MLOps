# СКИФ ЛР8. Оркестрация в Apache Airflow

Команда team-3, Т.МО41, Еськов Владимир. [DAG](../../airflow/dags/flight_pipeline.py) выполняет подготовку данных BTS, обучение, проверку качества и регистрацию кандидата. Каждый этап запускается через BashOperator в ML-окружении проекта. Параметр Airflow Variable `flight_min_auc` задаёт порог регистрации. При ошибке оценки Airflow пропускает регистрацию.

14 декабря 2026 года ручная отправка стандартной веб-формы Airflow через авторизованный Flask-клиент создала запуск `manual__skif_lr8_20261214`. Задачи выполнил scheduler с SequentialExecutor. Все четыре завершились успешно. На тестовой части из 9 651 рейса ROC AUC составил 0,6321 при пороге 0,50. При пороге классификации 0,5 полнота и F1 равны нулю. MLflow зарегистрировал версию 1 модели `flight-delay-airflow` и присвоил ей alias `candidate`. [Результаты и контрольные суммы](../../reports/skif/lr8-airflow.json) · [Журнал задач](../../reports/skif/lr8-tasks.log)

## Воспроизведение

1. Восстановите `data/bts/atl_2026.csv` через DVC или из архива этой сдачи. MD5 файла — `bb0fdbb60462dd3c4f22aea8b0aa901f`.
2. В Python 3.12 создайте ML-окружение проекта с зависимостями из `requirements.lock`. Во втором окружении установите `apache-airflow==2.10.5` с [официальными constraints для Python 3.12](https://raw.githubusercontent.com/apache/airflow/constraints-2.10.5/constraints-3.12.txt).
3. В Airflow укажите каталог DAG `airflow/dags`. Задайте Variables `flight_repo` (абсолютный путь к репозиторию), `flight_python` (абсолютный путь к Python ML-окружения), `flight_artifacts` (выходная директория) и `flight_min_auc` (0.5). Запустите scheduler с каталогом исполняемых файлов Airflow в PATH.
4. В веб-интерфейсе включите `flight_pipeline` и нажмите **Trigger DAG**. В Grid откройте логи каждой задачи. В подкаталоге запуска появятся подготовленная выборка, модель, отчёт оценки, SQLite-реестр и `registration.json` с версией кандидата. Подкаталог соответствует SHA256 идентификатора запуска.

[Модель, исходный фрагмент BTS и протоколы](https://github.com/ESKoVV/T26_MLOps/releases/tag/skif-lr8-9-v1)
