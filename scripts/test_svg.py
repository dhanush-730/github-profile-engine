from svg_engine import SVGEngine

svg = SVGEngine()

svg.add_background()

svg.add_text(
    "GitHub Profile Engine",
    60,
    80,
    40
)

svg.save("test.svg")