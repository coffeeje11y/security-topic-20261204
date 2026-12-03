"""Print the report date and default filename as JSON."""

import argparse
from datetime import date, datetime, timedelta, timezone
import json


JST = timezone(timedelta(hours=9), "JST")


def report_date(explicit_date=None, now=None):
    if explicit_date is not None:
        day = date.fromisoformat(explicit_date)
        if day.isoformat() != explicit_date:
            raise ValueError("報告日は YYYY-MM-DD で指定してください")
        return day

    today = (now or datetime.now(JST)).astimezone(JST).date()
    return today + timedelta(days=(4 - today.weekday()) % 7)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", metavar="YYYY-MM-DD", help="報告日の明示指定")
    args = parser.parse_args()
    try:
        day = report_date(args.date)
    except (ValueError, OverflowError):
        parser.error("有効な報告日を YYYY-MM-DD で指定してください")
    iso_date = day.isoformat()
    filename = f"wr-hosoe-{iso_date.replace('-', '')}.md"
    print(json.dumps({"report_date": iso_date, "filename": filename}))


if __name__ == "__main__":
    main()
