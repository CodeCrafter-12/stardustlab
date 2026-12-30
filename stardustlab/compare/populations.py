"""Compare groups of rows within a dataset."""

from collections import defaultdict

from ..core.exceptions import ValidationError
from .statistics import numeric_values, summarize

__all__ = ["group_by", "compare_groups"]


def group_by(rows, column):
    """Split rows into groups by the value of ``column``."""
    if rows and column not in rows[0]:
        raise ValidationError(f"Unknown column '{column}'.")
    groups = defaultdict(list)
    for row in rows:
        groups[row[column] or "unknown"].append(row)
    return dict(groups)


def compare_groups(rows, group_column, value_column):
    """Summarise ``value_column`` for each group that has numbers."""
    return {
        name: summarize(members, value_column)
        for name, members in group_by(rows, group_column).items()
        if numeric_values(members, value_column)
    }
