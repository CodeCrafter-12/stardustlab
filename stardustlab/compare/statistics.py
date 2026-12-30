"""Summary statistics that cope with missing values."""

import math
import statistics

from ..core.exceptions import ValidationError

__all__ = ["numeric_values", "summarize"]


def numeric_values(rows, column):
    """Return the finite numbers in a column, skipping blank cells."""
    if rows and column not in rows[0]:
        raise ValidationError(f"Unknown column '{column}'.")
    values = []
    for row in rows:
        try:
            number = float(row[column])
        except ValueError:
            continue
        if math.isfinite(number):
            values.append(number)
    return values


def summarize(rows, column):
    """Return count, missing, min, median, mean and max for a column."""
    values = numeric_values(rows, column)
    if not values:
        raise ValidationError(f"Column '{column}' has no numeric values.")
    return {
        "count": len(values),
        "missing": len(rows) - len(values),
        "min": min(values),
        "median": statistics.median(values),
        "mean": statistics.fmean(values),
        "max": max(values),
    }
