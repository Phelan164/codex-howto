"""Check receipt synchronization and invalid seed dataset rejection."""
import csv
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/build_benchmark_data.py"
spec = importlib.util.spec_from_file_location("benchmark_data", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class BenchmarkDataTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.source = Path(self.temp.name) / "runs.csv"
        with (ROOT / "examples/measurements/engineering-loop-runs.csv").open(newline="") as stream:
            reader = csv.DictReader(stream)
            self.fields = reader.fieldnames
            self.rows = list(reader)

    def write_source(self):
        with self.source.open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=self.fields)
            writer.writeheader()
            writer.writerows(self.rows)

    def test_committed_data_matches_receipts(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_changed_receipt_fails_check_then_regenerates(self):
        self.rows[0]["total_tokens"] = "400000"
        self.write_source()
        output = ROOT / "site/app/benchmark-data.json"
        result = subprocess.run([sys.executable, str(SCRIPT), "--source", str(self.source), "--output", str(output), "--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("stale", result.stderr)
        regenerated = Path(self.temp.name) / "benchmark-data.json"
        command = [sys.executable, str(SCRIPT), "--source", str(self.source), "--output", str(regenerated)]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        result = subprocess.run(command + ["--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(module.build_data(self.source)["tasks"]["backend"]["control"]["tokens"], 400000)

    def test_missing_duplicate_and_invalid_rows_are_rejected(self):
        original = self.rows.copy()
        for rows in (original[:-1], original + [original[0]],
                     [dict(original[0], accepted="unknown")] + original[1:],
                     [dict(original[0], total_tokens="-1")] + original[1:]):
            with self.subTest(rows=rows):
                self.rows = rows
                self.write_source()
                with self.assertRaises(ValueError):
                    module.build_data(self.source)
