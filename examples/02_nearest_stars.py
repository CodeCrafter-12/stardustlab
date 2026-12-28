"""Find the nearest stars among those bright enough to see easily.

The bundled star table only holds stars of apparent magnitude 4 or brighter,
so faint neighbours such as Proxima Centauri are not in it.

Run:  python 02_nearest_stars.py
"""

from stardustlab.compare import bias_notes, compare_stars
from stardustlab.data import load
from stardustlab.provenance import cite

LIGHT_YEARS_PER_PARSEC = 3.26156


def main():
    stars = [s for s in load("bright_stars") if s["dist"]]
    nearest = sorted(stars, key=lambda s: float(s["dist"]))[:10]

    print("Ten nearest stars of magnitude 4 or brighter\n")
    print(f"{'Star':<20}{'Light years':>12}{'Magnitude':>11}  Spectrum")
    for star in nearest:
        name = star["proper"] or star["bf"]
        light_years = float(star["dist"]) * LIGHT_YEARS_PER_PARSEC
        print(f"{name:<20}{light_years:>12.2f}{float(star['mag']):>11.2f}"
              f"  {star['spect']}")

    result = compare_stars("Sirius", "Vega")
    print(f"\nSirius looks {result['brightness_ratio']:.1f} times brighter "
          "than Vega.")
    print(f"In visible light it gives off {result['luminosity_ratio']:.2f} "
          "times as much as Vega.")

    for note in bias_notes("bright_stars"):
        print("\nCaveat:", note)
    print(cite("bright_stars"))


if __name__ == "__main__":
    main()
