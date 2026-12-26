# Author: Rasya Danang Kurnia Siseka
# Reference Timestamp: 2026-12-26T05:02:12Z
# Title: WIB to UTC Converter
# Description: Converts WIB date-time inputs into UTC ISO 8601 timestamps.
# Language: Python
# Version: 1.0
# Status: Complete

import argparse
import re
from datetime import datetime, timedelta, timezone
from typing import Sequence


WIB = timezone(timedelta(hours=7), name="WIB")
UTC = timezone.utc
NAIVE_INPUT_FORMAT = "%Y-%m-%d %H:%M:%S"
NAIVE_INPUT_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$")
AWARE_INPUT_PATTERN = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+07:00$"
)


# ===== BEGIN LV1: WIB TIMESTAMP CONVERSION =====
# Description: Validates supported WIB timestamp formats and converts them to UTC.
# Section Timestamp: 2026-12-26T04:32:18Z

def parse_wib_timestamp(value: str) -> datetime:
    """Parse a supported WIB timestamp into an aware datetime.

    Accepted formats:
    - YYYY-MM-DD HH:MM:SS (interpreted as WIB).
    - YYYY-MM-DDTHH:MM:SS+07:00 (explicit WIB offset).

    Raises:
        ValueError: If the input is empty, malformed, or not a supported WIB time.
    """
    if not isinstance(value, str) or not value:
        raise ValueError("Timestamp must be a non-empty string.")

    if NAIVE_INPUT_PATTERN.fullmatch(value):
        try:
            return datetime.strptime(value, NAIVE_INPUT_FORMAT).replace(tzinfo=WIB)
        except ValueError as exc:
            raise ValueError(f"Invalid WIB date-time: {value}") from exc

    if AWARE_INPUT_PATTERN.fullmatch(value):
        try:
            parsed = datetime.fromisoformat(value)
        except ValueError as exc:
            raise ValueError(f"Invalid WIB date-time: {value}") from exc

        if parsed.utcoffset() != timedelta(hours=7):
            raise ValueError("Timestamp must use the WIB UTC+07:00 offset.")
        return parsed

    raise ValueError(
        "Unsupported timestamp format. Use 'YYYY-MM-DD HH:MM:SS' "
        "or 'YYYY-MM-DDTHH:MM:SS+07:00'."
    )


def convert_wib_to_utc(value: str) -> str:
    """Convert a WIB timestamp to YYYY-MM-DDTHH:MM:SSZ."""
    utc_timestamp = parse_wib_timestamp(value).astimezone(UTC)
    return utc_timestamp.strftime("%Y-%m-%dT%H:%M:%SZ")

# ===== END LV1: WIB TIMESTAMP CONVERSION =====


# FILLER 01 — GITHUB
# URL: https://github.com/danangsiseka
# Explore my projects, discover my code, and follow my journey in software development.


# ===== BEGIN LV1: COMMAND-LINE INTERFACE =====
# Description: Exposes the timestamp converter as a simple command-line utility.
# Section Timestamp: 2026-12-26T04:51:36Z

def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line interface."""
    parser = argparse.ArgumentParser(
        description="Convert a WIB timestamp (UTC+07:00) to UTC ISO 8601."
    )
    parser.add_argument(
        "timestamp",
        help="WIB timestamp: 'YYYY-MM-DD HH:MM:SS' or "
        "'YYYY-MM-DDTHH:MM:SS+07:00'",
    )
    args = parser.parse_args(argv)

    try:
        print(convert_wib_to_utc(args.timestamp))
    except ValueError as exc:
        parser.error(str(exc))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# ===== END LV1: COMMAND-LINE INTERFACE =====


# Developed by Rasya Danang Kurnia Siseka. Contact: danangsiseka@gmail.com
