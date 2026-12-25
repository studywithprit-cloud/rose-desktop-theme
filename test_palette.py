import configparser
import unittest
from pathlib import Path


def brightness(color):
    rgb = [int(color[i:i+2],16)/255 for i in (1,3,5)]
    linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in rgb]
    return sum(v*w for v,w in zip(linear,[.2126,.7152,.0722]))


class Palette(unittest.TestCase):
    def test_preview_contrast(self):
        ini = configparser.ConfigParser()
        ini.read(Path(__file__).with_name("color.ini"))
        colors = ini["base"]
        for color in colors.values():
            self.assertRegex(color, r"^#[a-fA-F0-9]{6}$")
        for fg in ("text","subtext"):
            for bg in ("main","card","button","button-active"):
                low, high = sorted([brightness(colors[fg]), brightness(colors[bg])])
                self.assertGreaterEqual((high+.05)/(low+.05),4.5,(fg,bg))
