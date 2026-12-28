"""Draw a Hertzsprung-Russell diagram of the bright stars.

Needs Matplotlib:  pip install matplotlib
Run:  python 04_hr_diagram.py
"""

from stardustlab.see import add_credit, hr_diagram
from stardustlab.share import save_figure

OUTPUT = "hr_diagram.png"


def main():
    figure, _ = hr_diagram(
        theme="dark",
        label=("Sirius", "Vega", "Betelgeuse", "Rigel", "Aldebaran"))
    add_credit(figure, ["bright_stars"])
    save_figure(figure, OUTPUT)
    print(f"Saved {OUTPUT}")


if __name__ == "__main__":
    main()
