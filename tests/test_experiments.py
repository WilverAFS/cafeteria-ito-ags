import csv
import json
from experiments.runner import ExperimentRow, summary, write_csv, write_json

def rows():
    return [ExperimentRow(1, True, 12, 4, 5, 2, "stagnation", .1, 3),
            ExperimentRow(2, True, 16, 5, 7, 4, "max_generations", .2, 4)]

def test_summary_reports_runs_and_best():
    data=summary(rows()); assert data["runs"]==2 and data["valid_runs"]==2
    assert data["best_usable_chairs"]==16 and data["average_usable_chairs"]==14

def test_reports_are_written(tmp_path):
    csv_path=write_csv(rows(),tmp_path/"results.csv"); json_path=write_json(rows(),tmp_path/"results.json")
    with csv_path.open(encoding="utf-8") as file: assert len(list(csv.DictReader(file)))==2
    payload=json.loads(json_path.read_text(encoding="utf-8")); assert payload["summary"]["runs"]==2
