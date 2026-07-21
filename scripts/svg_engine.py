import svgwrite
from pathlib import Path


class SVGEngine:
    def __init__(self, width=1200, height=300):
        self.width = width
        self.height = height
        self.dwg = svgwrite.Drawing(
            size=(f"{width}px", f"{height}px")
        )

    def add_background(self, color="#0D1117"):
        self.dwg.add(
            self.dwg.rect(
                insert=(0, 0),
                size=("100%", "100%"),
                fill=color
            )
        )

    def add_text(self, text, x, y, size=32, color="white"):
        self.dwg.add(
            self.dwg.text(
                text,
                insert=(x, y),
                fill=color,
                font_size=size,
                font_family="Arial"
            )
        )

    def save(self, filename):
        Path("generated").mkdir(exist_ok=True)
        self.dwg.saveas(f"generated/{filename}")

    def add_line(self, start, end, color="white", width=2):
        self.dwg.add(
            self.dwg.line(
                start=start,
                end=end,
                stroke=color,
                stroke_width=width,
            )
        )


    def add_circle(self, center, radius, color="white"):
        self.dwg.add(
            self.dwg.circle(
                center=center,
                r=radius,
                fill=color,
            )
        )


    def add_rectangle(self, insert, size, color="white"):
        self.dwg.add(
            self.dwg.rect(
                insert=insert,
                size=size,
                fill=color,
            )
        )