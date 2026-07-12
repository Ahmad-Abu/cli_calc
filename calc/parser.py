import re


def parse(expr: str) -> tuple[float, str, float]:
    pattern = r"\s*(-?\d+\.?\d*)\s*([+\-*/])\s*(-?\d+\.?\d*)\s*"
    match = re.match(pattern, expr)
    return float(match.group(1)), match.group(2), float(match.group(3))