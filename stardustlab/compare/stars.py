"""Side-by-side comparison of bright stars."""

from ..explore.stars import find_star

__all__ = ["compare_stars"]


def compare_stars(first, second):
    """Compare two stars by proper name.

    ``brightness_ratio`` is how many times brighter the first star looks
    from Earth. ``luminosity_ratio`` compares visual-band light output.
    """
    a, b = find_star(first), find_star(second)

    def ratio(column):
        return 10 ** (0.4 * (float(b[column]) - float(a[column])))

    return {
        "first": a,
        "second": b,
        "brightness_ratio": ratio("mag"),
        # HYG records an unknown distance as 100000 parsecs.
        "luminosity_ratio": ratio("absmag") if all(
            float(s["dist"]) < 100_000 for s in (a, b)) else None,
    }
