#!/usr/bin/env python3
"""SRON-inspired categorical and sequential color palettes for Matplotlib."""

from matplotlib.colors import LinearSegmentedColormap


def _validate_number_of_patches(number_of_patches):
    if isinstance(number_of_patches, bool) or not isinstance(number_of_patches, int):
        raise TypeError("number_of_patches must be an integer")
    if number_of_patches < 1:
        raise ValueError("number_of_patches must be at least 1")


class Colormap:
    """Base colormap built from the SRON default color scheme."""

    name = "SRON"
    colorscheme = [
        "#FFFFFF",
        "#DDAA33",
        "#BB5566",
        "#004488",
        "#000000",
    ]

    def __init__(self, number_of_patches=4):
        """Create a Matplotlib colormap with the requested discrete resolution."""
        _validate_number_of_patches(number_of_patches)
        self.number_of_patches = number_of_patches
        self.colormap = None
        self.generate()

    def __call__(self, value):
        return self.colormap(value)

    def generate(self):
        """Build or rebuild the underlying Matplotlib colormap."""
        self.colormap = LinearSegmentedColormap.from_list(
            self.name,
            self.colorscheme,
            N=self.number_of_patches,
        )


class BrightColormap(Colormap):
    """High-contrast palette for categorical scientific plots."""

    name = "SRON Bright"

    def __init__(self, number_of_patches=4, grey=True):
        self.colorscheme = [
            "#4477AA",
            "#66CCEE",
            "#228833",
            "#CCBB44",
            "#EE6677",
            "#AA3377",
        ]
        if grey:
            self.colorscheme.append("#BBBBBB")
        super().__init__(number_of_patches)


class VibrantColormap(Colormap):
    """Vivid palette for presentations and attention-sensitive plots."""

    name = "SRON Vibrant"

    def __init__(self, number_of_patches=4, grey=True):
        self.colorscheme = [
            "#0077BB",
            "#33BBEE",
            "#009988",
            "#EE7733",
            "#CC3311",
            "#EE3377",
        ]
        if grey:
            self.colorscheme.append("#BBBBBB")
        super().__init__(number_of_patches)


class MutedColormap(Colormap):
    """Low-saturation palette for reports and accessible publication figures."""

    name = "SRON Muted"

    def __init__(self, number_of_patches=4, grey=True):
        self.colorscheme = [
            "#332288",
            "#88CCEE",
            "#44AA99",
            "#117733",
            "#999933",
            "#DDCC77",
            "#CC6677",
            "#882255",
            "#AA4499",
        ]
        if grey:
            self.colorscheme.append("#DDDDDD")
        super().__init__(number_of_patches)


