
def parse_duration(s: str) -> int:
    import re

    match = re.fullmatch(r'(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?', s)

    if not match or not any(group is not None for group in match.groups()):
        raise ValueError("Invalid duration format")

    hours, minutes, seconds = match.groups()

    return (
        int(hours or 0) * 3600
        + int(minutes or 0) * 60
        + int(seconds or 0)
    )
