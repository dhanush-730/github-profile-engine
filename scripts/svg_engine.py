import svgwrite
from pathlib import Path


class SVGEngine:

    def __init__(self, width=1200, height=300):

        self.dwg = svgwrite.Drawing(
            size=(width, height)
        )

    def add_background(self, color):

        self.dwg.add(
            self.dwg.rect(
                insert=(0, 0),
                size=("100%", "100%"),
                fill=color
            )
        )

    def add_text(
            self,
            text,
            x,
            y,
            size=30,
            color="white",
            weight="normal"
    ):

        self.dwg.add(
            self.dwg.text(
                text,
                insert=(x, y),
                fill=color,
                font_size=size,
                font_family="Segoe UI",
                font_weight=weight
            )
        )

    def add_line(
            self,
            start,
            end,
            color="#30363D",
            width=2
    ):

        self.dwg.add(
            self.dwg.line(
                start=start,
                end=end,
                stroke=color,
                stroke_width=width
            )
        )

    def add_circle(
            self,
            center,
            radius,
            color="#58A6FF"
    ):

        self.dwg.add(
            self.dwg.circle(
                center=center,
                r=radius,
                fill=color
            )
        )

    def save(self, filename):

        Path("generated").mkdir(exist_ok=True)

        self.dwg.saveas(f"generated/{filename}")