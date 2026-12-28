# Explain mode

Get a plain-language meaning for an astronomy term.

```python
from stardustlab.core import explain, topics

print(topics())            # every term available
print(explain("parsec"))
```

Built-in terms: `absolute_magnitude`, `apparent_magnitude`, `au`, `light_year`, `parsec`.

<img src="https://raw.githubusercontent.com/Stardust-and-Space/stardustlab/main/assets/earth.gif" alt="Earth spinning" width="160" align="center">

## Add your own term

```python
from stardustlab.core import add_explanation, explain

add_explanation("nebula", "A cloud of gas and dust in space.")
print(explain("nebula"))
```

Your term lasts until the program ends.

Next: [Contributing](contributing.md)
