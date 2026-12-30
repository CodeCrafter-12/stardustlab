"""Show how the way data is collected shapes what it contains."""

from ..core.exceptions import ValidationError
from .populations import group_by
from .statistics import numeric_values

__all__ = ["missing_fraction", "method_shares", "bias_notes"]

_NOTES = {
    "exoplanets": (
        "Each detection method favours certain planets: radial velocity and "
        "transits find close-in planets more easily, while direct imaging "
        "favours large, young planets far from their stars.",
        "Only planets within 30 parsecs are included.",
    ),
    "bright_stars": (
        "A brightness cut over-represents luminous stars and leaves out most "
        "nearby dwarfs.",
    ),
    "asteroids": (
        "Only near-Earth asteroids with a measured diameter of 2 km or more "
        "are included.",
    ),
    "comets": ("Only comets with a measured diameter are included.",),
}


def missing_fraction(rows, column):
    """Return the share of rows without a number in ``column``."""
    if not rows:
        raise ValidationError("There are no rows to examine.")
    return 1 - len(numeric_values(rows, column)) / len(rows)


def method_shares(rows, column="discoverymethod"):
    """Return the fraction of rows found by each method, largest first."""
    groups = group_by(rows, column)
    ordered = sorted(groups.items(), key=lambda item: -len(item[1]))
    return {name: len(members) / len(rows) for name, members in ordered}


def bias_notes(dataset):
    """Return caveats about a bundled dataset (may be empty)."""
    return _NOTES.get(dataset, ())
