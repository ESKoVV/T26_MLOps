"""Run one stage in the project's ML environment, isolated from Airflow dependencies."""

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from mlops_flight_delay.orchestration import (
    evaluate_stage,
    preprocess_stage,
    train_stage,
    validate_stage,
)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("preprocess", "train", "evaluate", "register"))
    parser.add_argument("--artifacts", type=Path, required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--minimum-auc", type=float, required=True)
    args = parser.parse_args()
    root = args.artifacts.resolve()
    run = root / hashlib.sha256(args.run_id.encode()).hexdigest()
    run.mkdir(parents=True, exist_ok=True)
    prepared = run / "prepared.csv"
    model = run / "model.joblib"
    if args.stage == "preprocess":
        data = Path("data/bts/atl_2026.csv")
        validate_stage(data, Path("data/contract_bts.json"), run / "validation.json")
        result = preprocess_stage(data, prepared)
        (run / "preprocess.json").write_text(json.dumps(result))
    elif args.stage == "train":
        result = train_stage(
            prepared,
            model,
            n_estimators=80,
            max_depth=4,
            random_state=42,
            report_path=run / "training.json",
        )
    elif args.stage == "evaluate":
        result = evaluate_stage(
            prepared,
            model,
            run / "evaluation.json",
            threshold=0.5,
            minimum_roc_auc=args.minimum_auc,
        )
        result["prepared_sha256"] = json.loads((run / "preprocess.json").read_text())["sha256"]
        (run / "summary.json").write_text(json.dumps(result))
    else:
        sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
        subprocess.run(
            [
                sys.executable,
                "-m",
                "mlops_flight_delay.registry",
                "register",
                "--tracking-uri",
                f"sqlite:///{run / 'mlflow.db'}",
                "--model-name",
                "flight-delay-airflow",
                "--owner-team",
                "team-3",
                "--model",
                str(model),
                "--data",
                str(prepared),
                "--summary",
                str(run / "summary.json"),
                "--source-commit",
                sha,
                "--minimum-roc-auc",
                str(args.minimum_auc),
                "--output",
                str(run / "registration.json"),
            ],
            check=True,
            cwd=run,
        )
        result = json.loads((run / "registration.json").read_text())
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
