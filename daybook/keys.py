def confirmation_code(raw: str) -> str:
    """Canonical form of a front-desk confirmation code."""
    return " ".join(raw.strip().split())
