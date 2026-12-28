"""Explore the planets and build a scale model of the solar system.

Run:  python 01_exploring_solar_system.py
"""

from stardustlab.explore import get_planet, list_planets
from stardustlab.provenance import cite
from stardustlab.scale import light_travel_time, scale_model
from stardustlab.share import markdown_table

PLANETS = ("Mercury", "Venus", "Earth", "Mars",
           "Jupiter", "Saturn", "Uranus", "Neptune")


def main():
    print("Bodies in the planet table:", ", ".join(list_planets()))

    rows = [get_planet(name) for name in PLANETS]
    print("\nDiameter in km, distance from the Sun in millions of km\n")
    print(markdown_table(rows, columns=[
        "planet", "diameter", "distance_from_sun"]))

    # The table stores millions of km. 1 au is about 149.6 million km.
    distances_au = {r["planet"]: float(r["distance_from_sun"]) / 149.6
                    for r in rows}

    print("\nScale model with 1 au = 1 metre:")
    for name, metres in scale_model(distances_au).items():
        minutes = light_travel_time(distances_au[name], "au").value / 60
        print(f"  {name:<8} {metres:6.2f} m   sunlight takes {minutes:6.1f} min")

    print("\n" + cite("solar_system"))


if __name__ == "__main__":
    main()
