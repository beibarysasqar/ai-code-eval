import re

def parse_duration(s: str) -> int:
    match = re.fullmatch(r'^(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?$', s)
    if not match:
        raise ValueError
    h, m, sec = match.groups()
    if h is None and m is None and sec is None:
        raise ValueError
    hours = int(h) if h else 0
    minutes = int(m) if m else 0
    seconds = int(sec) if sec else 0
    return hours * 3600 + minutes * 60 + seconds