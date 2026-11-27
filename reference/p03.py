import re

PATTERN = re.compile(r"(?:([0-9]+)h)?(?:([0-9]+)m)?(?:([0-9]+)s)?")


def parse_duration(s: str) -> int:
    match = PATTERN.fullmatch(s)
    # the pattern also matches "", which is not a valid duration
    if not s or match is None:
        raise ValueError(f"bad duration: {s!r}")
    hours, minutes, seconds = (int(g) if g else 0 for g in match.groups())
    return hours * 3600 + minutes * 60 + seconds
