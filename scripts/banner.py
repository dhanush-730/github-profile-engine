from config import Config
from svg_engine import SVGEngine


class Banner:

    def __init__(self):

        self.config = Config()

        self.svg = SVGEngine()

    def generate(self):

        theme = self.config.get("theme")

        self.svg.add_background(theme["background"])

        self.svg.add_text(
            self.config.get("name"),
            60,
            90,
            42,
            "white",
            "bold"
        )

        self.svg.add_text(
            self.config.get("tagline"),
            60,
            135,
            22,
            theme["secondary"]
        )

        self.svg.add_line(
            (60, 165),
            (500, 165),
            theme["primary"],
            2
        )

        self.svg.add_circle(
            (560, 160),
            5,
            theme["primary"]
        )

        self.svg.save("banner.svg")