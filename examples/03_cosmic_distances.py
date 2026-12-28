"""Picture astronomical distances and timescales.

Run:  python 03_cosmic_distances.py
"""

from stardustlab.scale import (
    compare_distances, cosmic_calendar, light_travel_time, travel_time)

VOYAGER_SPEED_KM_S = 17.0  # roughly the speed of Voyager 1


def main():
    print("How long light takes")
    print(f"  Sun to Earth:    {light_travel_time(1, 'au').value / 60:.1f} minutes")
    print(f"  Across 1 parsec: "
          f"{light_travel_time(1, 'pc').value / 31_557_600:.2f} years")

    ratio = compare_distances(1.3, "pc", 1, "au")
    print(f"\nThe nearest star system, about 1.3 pc away, is {ratio:,.0f} "
          "times farther than the Sun.")

    trip = travel_time(1.3, "pc", VOYAGER_SPEED_KM_S)
    print(f"At Voyager 1's speed the trip would take {trip.value:,.0f} years.")

    print("\nThe history of the universe squeezed into one year")
    events = [
        ("Sun forms", 4.6e9),
        ("Dinosaurs die out", 66e6),
        ("Early Homo sapiens", 3e5),
        ("Writing is invented", 5200),
    ]
    for label, years_ago in events:
        print(f"  {label:<22}{cosmic_calendar(years_ago)}")


if __name__ == "__main__":
    main()
