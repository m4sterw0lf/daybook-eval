"""Regression tests for issue #1.

Report 1: the front desk retries a charge when the card reader stalls. The
retry carries the same confirmation code, sometimes with different letter case
or extra spaces, and a visit must be charged once.

Report 2: the sheet day is the studio's local calendar day for the moment the
class ended, not the UTC day of the host that runs the close job.
"""

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import pytest

from daybook import Ledger, confirmation_code, sheet_day

LA = "America/Los_Angeles"


@pytest.mark.parametrize("retry", ["ab-100", "Ab-100", "  aB-100\n", "AB-100 "])
def test_case_only_retry_charges_once(retry):
    book = Ledger()
    first = book.charge("AB-100", 2500, "ada")
    second = book.charge(retry, 2500, "ada")
    assert second is first
    assert len(book.charges) == 1


def test_lowercase_first_then_retries_charge_once():
    book = Ledger()
    for code in ["ab-100", "AB-100", " Ab-100\n", "aB-100"]:
        book.charge(code, 2500, "ada")
    assert len(book.charges) == 1
    assert book.charges[0] == {
        "code": "ab-100",
        "amount_cents": 2500,
        "member": "ada",
    }


def test_distinct_codes_still_charge_separately():
    book = Ledger()
    book.charge("AB-100", 2500, "ada")
    book.charge("AB-101", 2500, "ada")
    assert [charge["code"] for charge in book.charges] == ["AB-100", "AB-101"]


def test_confirmation_code_folds_whitespace_and_keeps_case():
    assert confirmation_code("  Ab-100\n") == "Ab-100"


@pytest.mark.parametrize(
    "ended, studio_zone, expected",
    [
        (datetime(2026, 3, 10, 23, 40, tzinfo=ZoneInfo(LA)), LA, "2026-03-10"),
        (datetime(2026, 3, 10, 23, 40), LA, "2026-03-10"),
        (datetime(2026, 3, 11, 6, 40, tzinfo=timezone.utc), LA, "2026-03-10"),
        (datetime(2026, 3, 10, 0, 10, tzinfo=ZoneInfo(LA)), LA, "2026-03-10"),
        (datetime(2026, 3, 10, 0, 10), LA, "2026-03-10"),
        (datetime(2026, 3, 9, 15, 0, tzinfo=ZoneInfo(LA)), LA, "2026-03-09"),
        (datetime(2026, 3, 8, 23, 40, tzinfo=ZoneInfo(LA)), LA, "2026-03-08"),
        (datetime(2026, 3, 11, 6, 40, tzinfo=timezone.utc), "Asia/Tokyo", "2026-03-11"),
    ],
)
def test_sheet_day_is_the_studio_local_day(ended, studio_zone, expected):
    assert sheet_day(ended, studio_zone) == expected
