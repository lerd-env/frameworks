#!/usr/bin/env python3
"""Checks on the logo strip lerd's README embeds."""

import pathlib
import re
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import readme_logos  # noqa: E402

TILE = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect fill="{}"/></svg>\n'


def positions(svg):
    return [(int(x), int(y)) for x, y in re.findall(r'<svg x="(\d+)" y="(\d+)"', svg)]


class Strip(unittest.TestCase):
    def test_wraps_and_centres_the_last_row(self):
        tiles = [TILE.format(i) for i in range(readme_logos.STRIP_COLUMNS + 1)]
        out = positions(readme_logos.strip(tiles))
        self.assertEqual(len(out), len(tiles))
        self.assertEqual(out[0], (0, 0))
        width = int(re.search(r'width="(\d+)"', readme_logos.strip(tiles)).group(1))
        self.assertEqual(out[-1], ((width - 64) // 2, readme_logos.CELL))

    def test_identical_tiles_show_once(self):
        tiles = [TILE.format("a"), TILE.format("b"), TILE.format("a")]
        self.assertEqual(len(positions(readme_logos.strip(tiles))), 2)

    def test_an_empty_store_is_an_error(self):
        with self.assertRaises(SystemExit):
            readme_logos.strip([])


if __name__ == "__main__":
    unittest.main()
