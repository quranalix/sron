# SRON

SRON is a small Python library for creating Matplotlib colormaps from palettes
inspired by [Paul Tol's SRON color schemes](https://personal.sron.nl/~pault/).
The palettes are intended for scientific and data-visualization work, but this
project does not claim that every palette, combination, or rendered figure is
accessible or suitable for every viewer.

The project began as a minimal package that generated a default `LinearSegmentedColormap`.
Its direction is to remain lightweight, predictable, and useful in scientific and
data-visualization workflows while providing practical palettes for Jupyter notebooks,
reports, presentations, dashboards, and publication figures.

## Palette families and color cues

| Class | Purpose | Grey entry |
|---|---|---|
| `Colormap` | Default palette with a light-to-dark progression | No |
| `BrightColormap` | Bright palette for distinguishing series | Optional |
| `VibrantColormap` | Vivid palette for emphasis and presentation | Optional |
| `MutedColormap` | Softer palette for less visually forceful plots | Optional |

The hex values and palette families are based on the referenced schemes. The
short phrases in the tables are **suggested visual cues for this project**, to
help a reader remember or choose a color. They are not official meanings from
Paul Tol, universal color symbolism, or built-in data semantics. Meanings vary
with context and culture; none of these colors is inherently good or bad.

Do not use color by itself to communicate a critical distinction. Pair it with
labels, markers, patterns, or direct annotations, and check the final figure for
contrast and color-vision accessibility. A palette name or a mnemonic is not an
accessibility guarantee.

The swatches below are shown on a white page; appearance varies by display.
`grey=True` includes the optional grey entry, while `grey=False` omits it.

### Default

| Swatch | Color | Suggested cue |
|---|---|---|
| <span style="background-color:#FFFFFF;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | White `#FFFFFF` | Space, starting point |
| <span style="background-color:#DDAA33;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Golden yellow `#DDAA33` | Highlight, warmth |
| <span style="background-color:#BB5566;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Rose `#BB5566` | Change, emphasis |
| <span style="background-color:#004488;color:#FFFFFF;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Deep blue `#004488` | Focus, steadiness |
| <span style="background-color:#000000;color:#FFFFFF;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Black `#000000` | Strong contrast, endpoint |

### Bright

| Swatch | Color | Suggested cue |
|---|---|---|
| <span style="background-color:#4477AA;color:#FFFFFF;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Blue `#4477AA` | Steadiness, trust |
| <span style="background-color:#66CCEE;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Cyan `#66CCEE` | Clarity, openness |
| <span style="background-color:#228833;color:#FFFFFF;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Green `#228833` | Growth, progress |
| <span style="background-color:#CCBB44;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Yellow `#CCBB44` | Highlight, attention |
| <span style="background-color:#EE6677;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Rose-red `#EE6677` | Change, urgency |
| <span style="background-color:#AA3377;color:#FFFFFF;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Purple `#AA3377` | Distinction, imagination |
| <span style="background-color:#BBBBBB;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Grey `#BBBBBB` (optional) | Neutral, context |

### Vibrant

| Swatch | Color | Suggested cue |
|---|---|---|
| <span style="background-color:#0077BB;color:#FFFFFF;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Blue `#0077BB` | Steadiness, direction |
| <span style="background-color:#33BBEE;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Cyan `#33BBEE` | Clarity, openness |
| <span style="background-color:#009988;color:#FFFFFF;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Teal `#009988` | Balance, connection |
| <span style="background-color:#EE7733;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Orange `#EE7733` | Energy, action |
| <span style="background-color:#CC3311;color:#FFFFFF;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Red `#CC3311` | Change, urgency |
| <span style="background-color:#EE3377;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Magenta `#EE3377` | Expression, distinction |
| <span style="background-color:#BBBBBB;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Grey `#BBBBBB` (optional) | Neutral, context |

### Muted

| Swatch | Color | Suggested cue |
|---|---|---|
| <span style="background-color:#332288;color:#FFFFFF;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Indigo `#332288` | Depth, focus |
| <span style="background-color:#88CCEE;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Cyan `#88CCEE` | Calm, openness |
| <span style="background-color:#44AA99;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Teal `#44AA99` | Balance, connection |
| <span style="background-color:#117733;color:#FFFFFF;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Green `#117733` | Growth, continuity |
| <span style="background-color:#999933;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Olive `#999933` | Grounded, natural |
| <span style="background-color:#DDCC77;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Sand `#DDCC77` | Warmth, background |
| <span style="background-color:#CC6677;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Rose `#CC6677` | Change, care |
| <span style="background-color:#882255;color:#FFFFFF;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Wine `#882255` | Richness, emphasis |
| <span style="background-color:#AA4499;color:#FFFFFF;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Purple `#AA4499` | Distinction, imagination |
| <span style="background-color:#DDDDDD;color:#000000;">&nbsp;&nbsp;&nbsp;&nbsp;</span> | Pale grey `#DDDDDD` (optional) | Neutral, background |

## Installation

Create a virtual environment and install the package in editable mode:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
```

SRON requires Matplotlib.

## Quick start

```python
import matplotlib.pyplot as plt
from sron import BrightColormap, VibrantColormap, MutedColormap

values = [[0, 1, 2, 3], [4, 5, 6, 7]]

bright = BrightColormap(number_of_patches=8)
plt.imshow(values, cmap=bright.colormap)
plt.colorbar()
plt.show()
```

Each instance exposes a Matplotlib `LinearSegmentedColormap` as `.colormap`.
That colormap interpolates through the palette colors and can be passed to
Matplotlib plotting functions. The wrapper is also callable:

```python
color = bright(0.25)
```

## API

### `Colormap(number_of_patches=4)`

Creates the default SRON palette. `number_of_patches` must be a positive integer
and controls the number of entries in the generated colormap.

### `BrightColormap(number_of_patches=4, grey=True)`

Creates the bright palette. Set `grey=False` to omit the final grey color.

### `VibrantColormap(number_of_patches=4, grey=True)`

Creates the vibrant palette. Set `grey=False` to omit the final grey color.

### `MutedColormap(number_of_patches=4, grey=True)`

Creates the muted palette. Set `grey=False` to omit the pale grey color.

## Development

Run the test suite from the repository root:

```bash
python -m unittest discover -s tests
```

The package can be run directly from source, and editable installation is the
recommended development setup:

```bash
python -m pip install -e .
```

## Project roadmap

Possible next steps are:

1. Add automated checks for palette contrast and color-vision accessibility.
2. Provide optional discrete-map behavior alongside the current interpolated map.
3. Add more runnable Matplotlib examples and generated palette previews.
4. Add type hints and expand API documentation.
5. Add versioned releases and a package publishing workflow.

Keep contributions focused: preserve the simple object API, add test coverage before
changing palette behavior, and avoid dependencies unless they provide clear scientific
or visualization value.

## License

No license file is currently included. Until a license is added, the repository should
be treated as all rights reserved.
