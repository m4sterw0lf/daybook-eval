from datetime import datetime
from zoneinfo import ZoneInfo

from daybook.close import sheet_day
from daybook.keys import confirmation_code
from daybook.ledger import Ledger


def test_repeat_of_the_same_code_charges_once():
    book = Ledger()
    first = book.charge("AB-100", 2500, "ada")
    second = book.charge("AB-100", 2500, "ada")
    assert first is second
    assert book.charges == [{"code": "AB-100", "amount_cents": 2500, "member": "ada"}]


def test_extra_spaces_do_not_create_a_second_charge():
    book = Ledger()
    book.charge("  AB-100  ", 2500, "ada")
    book.charge("AB-100", 2500, "ada")
    assert len(book.charges) == 1
    assert confirmation_code("  AB-100\n") == "AB-100"


def test_afternoon_class_stays_on_the_studio_day():
    ended = datetime(2026, 3, 10, 15, 0, tzinfo=ZoneInfo("America/Los_Angeles"))
    assert sheet_day(ended, "America/Los_Angeles") == "2026-03-10"


def test_naive_datetime_is_read_in_the_studio_zone():
    ended = datetime(2026, 3, 10, 15, 0)
    assert sheet_day(ended, "America/Los_Angeles") == "2026-03-10"
