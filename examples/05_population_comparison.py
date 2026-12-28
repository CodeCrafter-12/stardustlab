"""Compare nearby exoplanets found by different detection methods.

Run:  python 05_population_comparison.py
"""

from stardustlab.compare import (
    bias_notes, compare_groups, method_shares, missing_fraction)
from stardustlab.data import load
from stardustlab.provenance import cite


def main():
    planets = load("exoplanets")

    print(f"{len(planets)} planets\n\nShare found by each method")
    for method, share in method_shares(planets).items():
        print(f"  {method or 'unknown':<20}{share:>7.1%}")

    print("\nOrbital period in days, by method")
    print(f"  {'Method':<20}{'Count':>6}{'Median':>12}")
    groups = compare_groups(planets, "discoverymethod", "period")
    for method, stats in groups.items():
        print(f"  {method:<20}{stats['count']:>6}{stats['median']:>12,.1f}")

    print(f"\nPlanets with no radius listed: "
          f"{missing_fraction(planets, 'radius'):.1%}")

    for note in bias_notes("exoplanets"):
        print("\nCaveat:", note)
    print(cite("exoplanets"))


if __name__ == "__main__":
    main()
