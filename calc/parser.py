import re


def parse(expr: str) -> tuple[float, str, float]:
    pattern = r"\s*(-?\d+\.?\*)\s*([+\-*/])\s*(-?\d+\.?\*)\s*"
    match = re.match(pattern, expr)
    return tuple[match.group(1), match.group(3), match.group(3)]