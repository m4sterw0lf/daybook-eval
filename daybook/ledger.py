from daybook.keys import confirmation_code


class Ledger:
    def __init__(self) -> None:
        self._seen: dict[str, dict] = {}
        self.charges: list[dict] = []

    def charge(self, code: str, amount_cents: int, member: str) -> dict:
        key = confirmation_code(code)
        # A card-reader retry may only change letter case, so look up folded.
        lookup = key.casefold()
        existing = self._seen.get(lookup)
        if existing is not None:
            return existing
        record = {"code": key, "amount_cents": amount_cents, "member": member}
        self._seen[lookup] = record
        self.charges.append(record)
        return record
