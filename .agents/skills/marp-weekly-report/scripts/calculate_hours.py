"""Read a Markdown time log and print validated totals as JSON."""

import argparse
from collections import Counter
from datetime import date, datetime, time, timedelta
import json
from pathlib import Path
import re


BASE_MINUTES = 2400
REQUIRED_COLUMNS = {"日付", "開始", "終了", "プロジェクト"}
FULL_DATE = r"[0-9]{4}[-/][0-9]{1,2}[-/][0-9]{1,2}"


def full_date(value):
    if not re.fullmatch(FULL_DATE, value):
        raise ValueError(f"不正な日付: {value}")
    return date(*map(int, re.split(r"[-/]", value)))


def read_period(lines):
    for line in lines:
        if re.match(r"^\s*対象期間\s*[:：]", line):
            match = re.fullmatch(
                rf"\s*対象期間\s*[:：]\s*({FULL_DATE})\s*[～〜~]\s*({FULL_DATE})\s*",
                line,
            )
            if not match:
                raise ValueError("対象期間には年を含む開始日と終了日が必要です")
            start, end = map(full_date, match.groups())
            if start > end:
                raise ValueError("対象期間の終了日が開始日より前です")
            return start, end
    return None


def activity_date(value, period):
    if re.fullmatch(r"[0-9]{1,2}/[0-9]{1,2}", value):
        if period is None:
            raise ValueError("月/日の記録には年を含む対象期間が必要です")
        month, day = map(int, value.split("/"))
        matches = []
        for year in range(period[0].year, period[1].year + 1):
            try:
                candidate = date(year, month, day)
            except ValueError:
                continue
            if period[0] <= candidate <= period[1]:
                matches.append(candidate)
        if len(matches) != 1:
            raise ValueError(f"対象期間から日付を一意に特定できません: {value}")
        return matches[0]
    result = full_date(value)
    if period is not None and not period[0] <= result <= period[1]:
        raise ValueError(f"対象期間外の日付: {value}")
    return result


def clock_time(value):
    if not re.fullmatch(r"[0-9]{1,2}:[0-9]{2}", value):
        raise ValueError(f"不正な時刻: {value}")
    try:
        return time(*map(int, value.split(":")))
    except ValueError as error:
        raise ValueError(f"不正な時刻: {value}") from error


def cells(line):
    line = line.strip().removeprefix("|")
    if line.endswith("|") and not line.endswith(r"\|"):
        line = line[:-1]
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line)]


def read_entries(lines, period):
    for index, line in enumerate(lines):
        header = cells(line)
        if REQUIRED_COLUMNS <= set(header):
            break
    else:
        raise ValueError("活動時間の表が見つかりません")

    separator = cells(lines[index + 1]) if index + 1 < len(lines) else []
    if len(set(header)) != len(header) or len(separator) != len(header) or not all(
        re.fullmatch(r":?-{3,}:?", cell) for cell in separator
    ):
        raise ValueError(f"{index + 1}行目: 表の見出しまたは区切り行が不正です")

    entries = []
    for number, line in enumerate(lines[index + 2:], start=index + 3):
        if not line.strip() or "|" not in line:
            break
        values = cells(line)
        if len(values) != len(header) or not all(values):
            raise ValueError(f"{number}行目: 記録に欠落があります")
        row = dict(zip(header, values))
        try:
            day = activity_date(row["日付"], period)
            start = datetime.combine(day, clock_time(row["開始"]))
            end = datetime.combine(day, clock_time(row["終了"]))
            if end <= start:
                raise ValueError("終了時刻は同日の開始時刻より後である必要があります")
        except ValueError as error:
            raise ValueError(f"{number}行目: {error}") from error
        entries.append((start, end, row["プロジェクト"], number))

    if not entries:
        raise ValueError("活動の記録行がありません")
    return entries


def summarize(minutes):
    return {"minutes": minutes, "percentage": minutes * 100 / BASE_MINUTES}


def calculate(text):
    lines = text.splitlines()
    entries = sorted(read_entries(lines, read_period(lines)))
    totals = Counter()
    previous_end = None
    previous_line = None
    for start, end, project, number in entries:
        if previous_end is not None and start < previous_end:
            raise ValueError(f"{previous_line}行目と{number}行目の活動時間帯が重複しています")
        totals[project] += (end - start) // timedelta(minutes=1)
        previous_end, previous_line = end, number
    return {
        "projects": {project: summarize(minutes) for project, minutes in totals.items()},
        "total": summarize(sum(totals.values())),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=Path("input/time-log.md"))
    args = parser.parse_args()
    try:
        result = calculate(args.path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
