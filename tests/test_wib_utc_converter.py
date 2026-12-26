# Author: Rasya Danang Kurnia Siseka
# Timestamp: 2026-12-26T05:06:12Z
# Title: WIB to UTC Converter Tests
# Description: Verifies supported inputs, UTC output, and validation behavior.
# Language: Python
# Version: 1.0 
# Status: Complete

import unittest
from datetime import datetime, timedelta

from wib_utc_converter import convert_wib_to_utc, parse_wib_timestamp


# ===== BEGIN LV1: CONVERTER TESTS =====
# Description: Covers conversion examples and rejects unsupported timestamp inputs.
# Section Timestamp: 2026-12-26T05:03:34Z

class WibUtcConverterTests(unittest.TestCase):
    def test_converts_naive_wib_input(self) -> None:
        self.assertEqual(
            convert_wib_to_utc("2026-12-26 12:02:12"),
            "2026-12-26T05:02:12Z",
        )

    def test_converts_explicit_wib_offset(self) -> None:
        self.assertEqual(
            convert_wib_to_utc("2026-12-26T12:02:12+07:00"),
            "2026-12-26T05:02:12Z",
        )

    def test_parsed_datetime_is_wib_aware(self) -> None:
        parsed = parse_wib_timestamp("2026-12-26 12:02:12")
        self.assertEqual(parsed.utcoffset(), timedelta(hours=7))

    def test_rejects_other_utc_offsets(self) -> None:
        with self.assertRaises(ValueError):
            convert_wib_to_utc("2026-12-26T12:02:12+08:00")

    def test_rejects_unsupported_format(self) -> None:
        with self.assertRaises(ValueError):
            convert_wib_to_utc("26-12-2026 12:02:12")

    def test_rejects_invalid_calendar_date(self) -> None:
        with self.assertRaises(ValueError):
            convert_wib_to_utc("2026-02-30 12:02:12")

    def test_rejects_empty_input(self) -> None:
        with self.assertRaises(ValueError):
            convert_wib_to_utc("")


if __name__ == "__main__":
    unittest.main()

# ===== END LV1: CONVERTER TESTS =====

# FILLER 01 — GITHUB
# URL: https://github.com/danangsiseka
# Explore my projects, discover my code, and follow my journey in software development.

# Developed by Rasya Danang Kurnia Siseka. Contact: danangsiseka@gmail.com
