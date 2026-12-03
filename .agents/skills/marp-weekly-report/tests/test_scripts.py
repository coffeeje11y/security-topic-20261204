from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from calculate_hours import calculate
from get_report_date import report_date


def time_log(*rows, period="2026/12/28 ～ 2027/01/03"):
    return "\n".join((
        f"対象期間：{period}",
        "| 日付 | 開始 | 終了 | プロジェクト | 活動内容 |",
        "| --- | --- | --- | --- | --- |",
        *rows,
    ))


class CalculateHoursTests(unittest.TestCase):
    def test_rollover_and_unsorted_adjacent_records(self):
        result = calculate(time_log(
            "| 01/01 | 10:00 | 10:25 | 輪読 | 発表 |",
            "| 12/31 | 09:00 | 10:20 | 研究 | 分析 |",
            "| 2027-01-01 | 09:00 | 10:00 | 研究 | 実験 |",
        ))
        self.assertEqual(result["projects"]["研究"]["minutes"], 140)
        self.assertEqual(result["projects"]["輪読"]["minutes"], 25)
        self.assertEqual(result["total"], {"minutes": 165, "percentage": 6.875})

    def test_above_100_percent(self):
        rows = [f"| 12/{day} | 08:00 | 19:00 | 研究 | 実験 |" for day in range(28, 32)]
        self.assertEqual(calculate(time_log(*rows))["total"], {
            "minutes": 2640, "percentage": 110.0,
        })

    def test_invalid_records(self):
        cases = (
            ("| 12/31 | 24:00 | 12:00 | 研究 | 実験 |", "不正な時刻"),
            ("| 12/31 | 09:00 | 08:00 | 研究 | 実験 |", "終了時刻"),
            ("| 12/31 | 09:00 | | 研究 | 実験 |", "欠落"),
            ("| 12/31 | 09:00 | 10:00 | 研究 |", "欠落"),
            ("| 02/30 | 09:00 | 10:00 | 研究 | 実験 |", "日付"),
            ("| 2026-12-01 | 09:00 | 10:00 | 研究 | 実験 |", "対象期間外"),
        )
        for row, message in cases:
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, message):
                calculate(time_log(row))

    def test_empty_log(self):
        with self.assertRaisesRegex(ValueError, "記録行がありません"):
            calculate(time_log())

    def test_overlaps_between_projects(self):
        with self.assertRaisesRegex(ValueError, "4行目と5行目.*重複"):
            calculate(time_log(
                "| 12/31 | 09:00 | 11:00 | 研究 | 実験 |",
                "| 12/31 | 10:30 | 12:00 | 輪読 | 発表 |",
            ))

    def test_cli_reports_missing_file(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / "calculate_hours.py"), str(SCRIPTS / "missing.md")],
            capture_output=True, text=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("error", json.loads(result.stdout))


class ReportDateTests(unittest.TestCase):
    def test_upcoming_friday_each_weekday(self):
        monday = datetime(2026, 12, 28, 12, tzinfo=timezone.utc)
        for offset in range(7):
            with self.subTest(offset=offset):
                expected = date(2027, 1, 1) if offset <= 4 else date(2027, 1, 8)
                self.assertEqual(report_date(now=monday + timedelta(days=offset)), expected)

    def test_uses_jst_date_at_utc_boundary(self):
        friday_utc = datetime(2026, 12, 4, 15, tzinfo=timezone.utc)
        self.assertEqual(report_date(now=friday_utc), date(2026, 12, 11))

    def test_cli_explicit_date_and_filename(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / "get_report_date.py"), "--date", "2026-12-05"],
            check=True, capture_output=True, text=True,
        )
        self.assertEqual(json.loads(result.stdout), {
            "report_date": "2026-12-05", "filename": "wr-hosoe-20261205.md",
        })

    def test_cli_rejects_invalid_date(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / "get_report_date.py"), "--date", "2026-02-30"],
            capture_output=True, text=True, encoding="utf-8",
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("YYYY-MM-DD", result.stderr)


if __name__ == "__main__":
    unittest.main()
