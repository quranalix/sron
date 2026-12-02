import unittest

import sron
from sron import BrightColormap, Colormap, MutedColormap, VibrantColormap


class ColormapTests(unittest.TestCase):
    def test_default_colormap_name_and_resolution(self):
        colormap = Colormap(8)
        self.assertEqual(colormap.colormap.name, "SRON")
        self.assertEqual(colormap.colormap.N, 8)

    def test_all_named_colormaps_are_callable(self):
        for palette in (
            BrightColormap(6),
            VibrantColormap(6),
            MutedColormap(6),
        ):
            with self.subTest(palette=palette.name):
                color = palette(0.5)
                self.assertEqual(len(color), 4)

    def test_grey_can_be_disabled(self):
        bright = BrightColormap(4, grey=False)
        vibrant = VibrantColormap(4, grey=False)
        muted = MutedColormap(4, grey=False)

        self.assertNotIn("#BBBBBB", bright.colorscheme)
        self.assertNotIn("#BBBBBB", vibrant.colorscheme)
        self.assertNotIn("#DDDDDD", muted.colorscheme)

    def test_number_of_patches_must_be_positive_integer(self):
        for invalid in (0, -1):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    Colormap(invalid)

        for invalid in (True, 2.5, "8"):
            with self.subTest(invalid=invalid):
                with self.assertRaises(TypeError):
                    Colormap(invalid)

    def test_named_colors_remain_part_of_the_public_api(self):
        self.assertIn("blue", sron.__all__)
        self.assertEqual(sron.blue, "#4477AA")


if __name__ == "__main__":
    unittest.main()
