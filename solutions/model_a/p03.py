import re


_DURATION_RE = re.compile(r"(?:([0-9]+)h)?(?:([0-9]+)m)?(?:([0-9]+)s)?")


def parse_duration(s: str) -> int:
    if not isinstance(s, str):
        raise ValueError("Duration must be a string")

    match = _DURATION_RE.fullmatch(s)
    if match is None or not any(match.groups()):
        raise ValueError(f"Invalid duration format: {s!r}")

    hours = int(match.group(1)) if match.group(1) is not None else 0
    minutes = int(match.group(2)) if match.group(2) is not None else 0
    seconds = int(match.group(3)) if match.group(3) is not None else 0

    return hours * 3600 + minutes * 60 + seconds