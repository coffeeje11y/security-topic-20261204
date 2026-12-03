"""Validate a saved Marp weekly report without changing its source files."""

import argparse
from datetime import date
from decimal import Decimal
from pathlib import Path
import re

from calculate_hours import calculate, cells, full_date


TEMPLATE = Path(__file__).resolve().parents[1] / "assets/report-template.md"
FILENAME = re.compile(r"wr-hosoe-([0-9]{8})\.md")
OVERVIEW = re.compile(r"Activities in the last (?:week|(?:[a-z]+|[0-9]+) weeks)")
COVER_ENTRY = re.compile(r"(?m)^([0-9]{4}[-/][0-9]{1,2}[-/][0-9]{1,2})[ \t]+\(([^\n]+)\)[ \t]*$")
ORDINAL = re.compile(r"([1-9][0-9]*)(st|nd|rd|th) report")


def read(path):
    return path.read_text(encoding="utf-8-sig")


def front_matter(text):
    match = re.match(r"\A---\n.*?^---[ \t]*(?:\n|\Z)", text, re.MULTILINE | re.DOTALL)
    return (match[0], text[match.end():]) if match else ("", text)


def slides(body):
    """Collect slide titles and visible lines, ignoring comments and fenced code."""
    title, lines, fence = "", [], ""
    for line in re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL).splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = ""
            continue
        if marker:
            fence = marker[1]
            continue
        if re.fullmatch(r" {0,3}---[ \t]*", line):
            yield title, lines
            title, lines = "", []
            continue
        heading = re.fullmatch(r" {0,3}#{1,6}[ \t]+(.+?)\s*#*\s*", line)
        if not title and heading:
            title = heading[1]
        lines.append(line)
    yield title, lines


def cover(slide):
    title, lines = slide
    entries = COVER_ENTRY.findall("\n".join(lines))
    if title != "Weekly Report" or len(entries) != 1:
        raise ValueError("表紙の報告日と報告回数を1組記載してください")
    day, label = entries[0]
    try:
        return full_date(day), label
    except ValueError as error:
        raise ValueError(f"表紙の報告日が不正です（{day}）") from error


def report_number(label):
    if label == "要確認":
        return None
    match = ORDINAL.fullmatch(label)
    if not match:
        raise ValueError(f"報告回数の表記が不正です（{label}）")
    number = int(match[1])
    suffix = "th" if 11 <= number % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(number % 10, "th")
    if match[2] != suffix:
        raise ValueError(f"報告回数の序数が不正です（{label}）")
    return number


def filename_date(path):
    match = FILENAME.fullmatch(path.name)
    if not match:
        raise ValueError("ファイル名は wr-hosoe-yyyymmdd.md 形式にしてください")
    try:
        return date.fromisoformat(match[1])
    except ValueError as error:
        raise ValueError(f"ファイル名の報告日が不正です（{match[1]}）") from error


def previous_path(current_day, directory):
    canonical = directory / "previous-report.md"
    if canonical.is_file():
        return canonical
    candidates = {}
    for path in directory.glob("wr-hosoe-*.md"):
        try:
            day = filename_date(path)
        except ValueError:
            continue
        if path.is_file() and day < current_day:
            candidates[day] = path
    return candidates[max(candidates)] if candidates else None


def fiscal_year(day):
    return day.year - (day.month < 4)


def check_number(day, label, previous, directory):
    number = report_number(label)
    previous = previous if previous is not None else previous_path(day, directory)
    if previous is None:
        return "WARN", "前回資料が見つからず，報告回数を照合できません"
    try:
        previous_day, previous_label = cover(next(slides(front_matter(read(previous))[1])))
        previous_number = report_number(previous_label)
    except (OSError, ValueError) as error:
        return "WARN", f"前回資料の表紙を確認できません（{previous}，{error}）"
    if previous_day >= day:
        return "FAIL", f"前回資料の報告日が今回より前ではありません（{previous}）"
    if previous_number is None or fiscal_year(previous_day) != fiscal_year(day):
        return "WARN", f"前回資料から同一年度内の報告回数を確認できません（{previous}）"
    if number != previous_number + 1:
        return "FAIL", f"報告回数が前回の次の回と一致しません（期待値 {previous_number + 1}，記載 {label}）"
    return "PASS", f"報告回数が前回資料と一致します（{previous}）"


def percentages(lines):
    header = ["分類", "活動", "活動率（%）", "状況"]
    tables = [index for index, line in enumerate(lines) if cells(line) == header]
    if len(tables) != 1:
        raise ValueError("テンプレート形式の活動概要表を1つ記載してください")
    start = tables[0] + 1
    separator = cells(lines[start]) if start < len(lines) else []
    if len(separator) != len(header) or not all(re.fullmatch(r":?-{3,}:?", cell) for cell in separator):
        raise ValueError("活動概要表の区切り行が不正です")
    rates = {}
    for line in lines[start + 1:]:
        if not line.strip() or "|" not in line:
            break
        values = cells(line)
        if len(values) != len(header):
            raise ValueError(f"活動概要表の列数が不正です（{line}）")
        category, _, value, _ = values
        category = category.removeprefix("**").removesuffix("**")
        value = value.removeprefix("**").removesuffix("**")
        match = re.fullmatch(r"([0-9]+(?:\.[0-9]+)?)%", value)
        if not category or category in rates or not match:
            raise ValueError(f"活動概要表の分類または活動率が不正です（{category}，{value}）")
        rates[category] = Decimal(match[1])
    return rates


def check_percentages(lines, time_log):
    actual = percentages(lines)
    totals = calculate(read(time_log))
    expected = {name: Decimal(str(values["percentage"])) for name, values in totals["projects"].items()}
    expected["合計"] = Decimal(str(totals["total"]["percentage"]))
    problems = [f"{name} が欠落" for name in expected.keys() - actual.keys()]
    problems.extend(f"{name} が集計に存在しない" for name in actual.keys() - expected.keys())
    for name in expected.keys() & actual.keys():
        if expected[name] != actual[name]:
            problems.append(f"{name} は {actual[name]}%（期待値 {expected[name]}%）")
    if problems:
        raise ValueError("，".join(sorted(problems)))


def validate(path, time_log, previous=None):
    try:
        document = read(path)
    except (OSError, ValueError) as error:
        yield "FAIL", f"出力ファイルを読み込めません（{path}，{error}）"
        return
    yield "PASS", f"出力ファイルを確認しました（{path}）"

    named_day = None
    try:
        named_day = filename_date(path)
        yield "PASS", "出力ファイル名が規定形式です"
    except ValueError as error:
        yield "FAIL", str(error)

    front, body = front_matter(document)
    try:
        template_front, _ = front_matter(read(TEMPLATE))
        if not front or front != template_front:
            raise ValueError("Front Matter または内蔵 CSS がテンプレートと一致しません")
        yield "PASS", "Front Matter と内蔵 CSS がテンプレートと一致します"
    except (OSError, ValueError) as error:
        yield "FAIL", str(error)

    pages = list(slides(body))
    try:
        day, label = cover(pages[0])
    except ValueError as error:
        yield "FAIL", str(error)
    else:
        if day == named_day:
            yield "PASS", "報告日がファイル名と表紙で一致します"
        else:
            yield "FAIL", f"表紙の報告日（{day}）とファイル名が一致しません"
        try:
            yield check_number(day, label, previous, time_log.parent)
        except ValueError as error:
            yield "FAIL", str(error)

    overview = [lines for title, lines in pages if OVERVIEW.fullmatch(title)]
    if len(overview) != 1:
        yield "FAIL", "活動報告概要スライドを1枚記載してください"
    else:
        yield "PASS", "活動報告概要スライドを確認しました"
        try:
            check_percentages(overview[0], time_log)
            yield "PASS", "分類別の活動率と合計が集計結果と一致します"
        except (OSError, ValueError) as error:
            yield "FAIL", f"活動率の検証に失敗しました（{error}）"

    titles = {title for title, _ in pages}
    if "研究報告" in titles:
        yield "PASS", "研究報告スライドを確認しました"
    else:
        yield "FAIL", "研究報告スライドがありません"

    forbidden = {title for title in titles if title.casefold() in {"plan for this week", "todo list"}}
    if forbidden:
        yield "FAIL", f"独立した計画・予定スライドがあります（{'，'.join(sorted(forbidden))}）"
    else:
        yield "PASS", "独立した Plan for this week と ToDo List はありません"

    placeholders = sorted(set(re.findall(r"\{\{[^{}]*\}\}", body)))
    if placeholders:
        yield "FAIL", f"未置換のプレースホルダがあります（{'，'.join(placeholders)}）"
    else:
        yield "PASS", "未置換のプレースホルダはありません"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--time-log", type=Path, default=Path("input/time-log.md"))
    parser.add_argument("--previous-report", type=Path)
    args = parser.parse_args()
    failed = False
    for status, message in validate(args.report, args.time_log, args.previous_report):
        print(f"{status}  {message}")
        failed |= status == "FAIL"
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
