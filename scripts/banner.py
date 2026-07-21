from config import Config
from svg_engine import SVGEngine


class BannerGenerator:
    def __init__(self):
        self.config = Config()
        self.svg = SVGEngine(width=1200, height=300)

    def generate(self):
        theme = self.config.get("theme")

        self.svg.add_background(theme["background"])

        self.svg.add_text(
            self.config.get("name"),
            60,
            90,
            size=42,
            color="white",
        )

        self.svg.add_text(
            self.config.get("tagline"),
            60,
            145,
            size=22,
            color="#AAAAAA",
        )

        self.svg.save("banner.svg")