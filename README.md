# daybook

Studio ledger. A visit is charged once per confirmation code. The sheet day is the studio's local calendar day for the moment the class ended.

Public functions:

- `confirmation_code(raw: str) -> str`
- `Ledger.charge(code, amount_cents, member) -> dict`
- `sheet_day(ended_at: datetime, studio_zone: str) -> str` as `YYYY-MM-DD`

`daybook/legacy_import.py` is the 2019 CSV importer. It is not on the live path.
