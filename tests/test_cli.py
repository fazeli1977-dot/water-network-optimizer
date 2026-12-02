import csv
import sys
from pathlib import Path

from water_network_optimizer.cli import main
from water_network_optimizer.io import export_results_to_csv
from water_network_optimizer.models import NetworkReport


def test_cli_creates_default_output_directory(tmp_path, monkeypatch):
    sample = Path(__file__).resolve().parents[1] / "examples" / "sample_network.json"
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", ["water_network_optimizer", str(sample)])

    main()

    with (tmp_path / "outputs" / "sizing_results.csv").open(newline="", encoding="utf-8") as output:
        rows = list(csv.reader(output))
    assert rows[0][0] == "Pipe ID"
    assert len(rows) > 1


def test_csv_export_creates_nested_directories(tmp_path):
    output = tmp_path / "nested" / "reports" / "results.csv"
    export_results_to_csv(NetworkReport(0.0, 0.0, []), str(output))
    assert output.is_file()
