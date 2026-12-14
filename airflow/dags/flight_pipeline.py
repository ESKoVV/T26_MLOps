"""Airflow 2.10 DAG. Set flight_repo, flight_python and flight_artifacts before triggering."""

from datetime import datetime, timezone

from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="flight_pipeline",
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    schedule=None,
    catchup=False,
    max_active_runs=1,
) as dag:
    tasks = []
    for stage in ("preprocess", "train", "evaluate", "register"):
        tasks.append(
            BashOperator(
                task_id=stage,
                bash_command=(
                    'cd "$REPO" && export PYTHONPATH="$REPO/src" && '
                    f'exec "$PYTHON" scripts/airflow_stage.py {stage} '
                    '--artifacts "$ARTIFACTS" --run-id "$RUN_ID" --minimum-auc "$MIN_AUC"'
                ),
                env={
                    "REPO": "{{ var.value.flight_repo }}",
                    "PYTHON": "{{ var.value.flight_python }}",
                    "ARTIFACTS": "{{ var.value.flight_artifacts }}",
                    "RUN_ID": "{{ run_id }}",
                    "MIN_AUC": "{{ var.value.get('flight_min_auc', '0.5') }}",
                },
                append_env=True,
            )
        )
    tasks[0] >> tasks[1] >> tasks[2] >> tasks[3]
