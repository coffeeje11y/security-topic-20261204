from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from test_scripts import SCRIPTS, time_log

from validate_report import TEMPLATE, front_matter, validate


FRONT, _ = front_matter(TEMPLATE.read_text(encoding="utf-8"))
REPORT = """# Weekly Report

細江

2027/01/08 (24th report)

---

# Activities in the last week

| 分類 | 活動 | 活動率（%） | 状況 |
| :--- | :--- | ---: | :--- |
| 研究 | 分析 | 2.5% | 進捗あり |
| 輪読 | 準備 | 1.875% | 完了 |
| **合計** | | **4.375%** | |

---

# 研究報告

## 今週の予定

<!-- ここに今週の予定を入力 -->
"""


class ValidateReportTests(unittest.TestCase):
    def setUp(self):
        directory = self.enterContext(TemporaryDirectory())
        self.root = Path(directory)
        self.report = self.root / "wr-hosoe-20270108.md"
        self.previous = self.root / "wr-hosoe-20261231.md"
        self.previous.write_text("# Weekly Report\n\n2026/12/31 (23rd report)\n", encoding="utf-8")
        self.log = self.root / "time-log.md"
        self.log.write_text(time_log(
            "| 01/01 | 10:00 | 11:00 | 研究 | 分析 |",
            "| 01/02 | 10:00 | 10:45 | 輪読 | 準備 |",
        ), encoding="utf-8")
        self.write_report()

    def write_report(self, body=REPORT, front=FRONT):
        self.report.write_text(front + "\n" + body, encoding="utf-8")

    def check(self, status, fragment):
        results = list(validate(self.report, self.log))
        self.assertTrue(
            any(level == status and fragment in message for level, message in results),
            results,
        )

    def cli(self):
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / "validate_report.py"),
             str(self.report), "--time-log", str(self.log)],
            capture_output=True, text=True, encoding="utf-8",
        )

    def test_valid_report_and_files_unchanged(self):
        paths = self.report, self.previous, self.log, TEMPLATE
        before = [path.read_bytes() for path in paths]
        result = self.cli()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual({line.split()[0] for line in result.stdout.splitlines()}, {"PASS"})
        self.assertEqual([path.read_bytes() for path in paths], before)

    def test_missing_report_fails_cli(self):
        self.report.unlink()
        result = self.cli()
        self.assertEqual(result.returncode, 1)
        self.assertIn("FAIL", result.stdout)

    def test_invalid_filename_and_date_mismatch(self):
        for name, message in (
            ("report.md", "ファイル名は"),
            ("wr-hosoe-20270230.md", "ファイル名"),
            ("wr-hosoe-20270109.md", "表紙の報告日"),
        ):
            with self.subTest(name=name):
                self.report = self.root / name
                self.write_report()
                self.check("FAIL", message)

    def test_invalid_cover_and_report_number(self):
        for old, new, message in (
            ("# Weekly Report", "# Detail", "表紙"),
            ("2027/01/08", "2027/02/30", "表紙の報告日が不正"),
            ("24th report", "23rd report", "前回の次の回"),
            ("24th report", "24rd report", "序数"),
        ):
            with self.subTest(new=new):
                self.write_report(REPORT.replace(old, new))
                self.check("FAIL", message)

    def test_previous_report_unavailable_is_warning(self):
        self.previous.unlink()
        result = self.cli()
        self.assertEqual(result.returncode, 0)
        self.assertIn("WARN", result.stdout)

    def test_latest_earlier_report_is_used(self):
        old = self.root / "wr-hosoe-20261230.md"
        old.write_text("# Weekly Report\n\n2026/12/30 (22nd report)\n", encoding="utf-8")
        self.check("PASS", self.previous.name)

    def test_explicit_previous_report_is_used(self):
        explicit = self.root / "custom.md"
        explicit.write_text("# Weekly Report\n\n2026/12/30 (22nd report)\n", encoding="utf-8")
        results = list(validate(self.report, self.log, explicit))
        self.assertTrue(any(status == "FAIL" and "期待値 23" in line for status, line in results))

    def test_fiscal_year_rollover_is_warning(self):
        self.previous = self.root / "previous-report.md"
        self.previous.write_text("# Weekly Report\n\n2026/03/31 (23rd report)\n", encoding="utf-8")
        self.write_report(REPORT.replace("24th report", "要確認"))
        self.check("WARN", "同一年度内")

    def test_front_matter_and_css_changes_fail(self):
        for original, replacement in (("marp:", "other:"), ("section", "article")):
            with self.subTest(original=original):
                self.assertIn(original, FRONT)
                self.write_report(front=FRONT.replace(original, replacement, 1))
                self.check("FAIL", "テンプレート")

    def test_activity_table_failures(self):
        for old, new, message in (
            ("Activities in the last week", "Overview", "活動報告概要"),
            ("2.5%", "2.51%", "研究 は"),
            ("2.5%", "2.5", "活動率が不正"),
            ("4.375%", "4.374%", "合計 は"),
            ("**合計**", "別分類", "合計 が欠落"),
            ("輪読 |", "研究 |", "分類または活動率"),
            ("輪読 |", "別分類 |", "別分類 が集計に存在しない"),
        ):
            with self.subTest(new=new):
                self.write_report(REPORT.replace(old, new))
                self.check("FAIL", message)

    def test_time_log_failure(self):
        self.log.write_text("記録なし", encoding="utf-8")
        self.check("FAIL", "活動時間の表")

    def test_missing_research_and_forbidden_slides(self):
        self.write_report(REPORT.replace("# 研究報告", "# 研究成果 (Output)"))
        self.check("FAIL", "研究報告スライド")
        for title in ("Plan for this week", "ToDo List"):
            with self.subTest(title=title):
                self.write_report(REPORT + f"\n---\n\n# {title}\n")
                self.check("FAIL", title)

    def test_non_slide_headings_do_not_satisfy_research_requirement(self):
        self.write_report(REPORT.replace("# 研究報告", "# 詳細\n\n## 研究報告"))
        self.check("FAIL", "研究報告スライド")
        self.write_report(REPORT.replace("# 研究報告", "```md\n# 研究報告\n```\n# 詳細"))
        self.check("FAIL", "研究報告スライド")

    def test_unreplaced_placeholder_fails(self):
        self.write_report(REPORT + "\n- {{NEXT_PLAN}}\n")
        self.check("FAIL", "{{NEXT_PLAN}}")
