"""Side-by-side comparison of exoplanets."""

from ..explore.exoplanets import find_exoplanet

__all__ = ["compare_exoplanets"]

_COLUMNS = ("mass", "radius", "period", "semimajoraxis", "system_distance")


def compare_exoplanets(first, second):
    """Return ``{column: (first, second, first / second)}``.

    Mass and radius are in Jupiter units, period in days, axis in au and
    distance in parsecs. Missing values and ratios are ``None``.
    """
    a, b = find_exoplanet(first), find_exoplanet(second)
    result = {}
    for column in _COLUMNS:
        x = float(a[column]) if a[column] else None
        y = float(b[column]) if b[column] else None
        ratio = x / y if x is not None and y else None
        result[column] = (x, y, ratio)
    return result
