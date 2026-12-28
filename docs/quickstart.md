# Quickstart

The bundled data works offline.

## 1. Find bright stars

```python
from stardustlab.explore import brightest_stars

for star in brightest_stars(3):
    print(star["proper"], star["mag"])
```

<img src="https://raw.githubusercontent.com/Stardust-and-Space/stardustlab/main/assets/earth.gif" alt="Earth spinning" width="160" align="center">

## 2. Measure with light

```python
from stardustlab.scale import light_travel_time

sunlight = light_travel_time(1, "au")
print(sunlight.value / 60, "minutes")
```

## 3. Draw a chart

Needs `stardustlab[plot]`.

```python
from stardustlab.see import hr_diagram
from stardustlab.share import save_figure

figure, axes = hr_diagram()
save_figure(figure, "hr_diagram.png")
```

![The chart this code creates](images/hr_diagram.png)

## Good to know

- Dataset values are text, so use `float()` before doing maths.
- The datasets are small subsets, not complete catalogues.

Next: [Explain mode](explain-mode.md)
