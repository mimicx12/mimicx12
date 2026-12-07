"""Build the profile's self-contained SVG artwork using only Python's standard library."""

from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONTS = "'Segoe UI', Ubuntu, Arial, sans-serif"
MONO = "'Cascadia Code', Consolas, 'Liberation Mono', monospace"
THEMES = {
    "dark": {
        "bg": "#0d131a",
        "panel": "#131d27",
        "border": "#263543",
        "grid": "#1c2c37",
        "text": "#eff6fa",
        "muted": "#9fb0bf",
        "accent": "#79e6c2",
        "accent_bg": "#162e2c",
        "blue": "#89bcf3",
        "code": "#bdd0df",
    },
    "light": {
        "bg": "#f4f8fa",
        "panel": "#ffffff",
        "border": "#d0dfe5",
        "grid": "#e0e9ed",
        "text": "#142b38",
        "muted": "#536c7a",
        "accent": "#087b61",
        "accent_bg": "#e1f3ec",
        "blue": "#31699a",
        "code": "#355468",
    },
}


def label(x, y, value, *, size=20, fill="currentColor", family=FONTS, extra=""):
    return (
        f'<text x="{x}" y="{y}" fill="{fill}" font-family="{escape(family, quote=True)}" '
        f'font-size="{size}" {extra}>{escape(value)}</text>'
    )


def document(width, height, title, description, content):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">\n'
        f'  <title id="title">{escape(title)}</title>\n'
        f'  <desc id="desc">{escape(description)}</desc>\n'
        f'{content}\n</svg>\n'
    )


def hero(theme):
    t = THEMES[theme]
    parts = [
        '<defs>',
        '  <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">',
        f'    <path d="M 40 0 L 0 0 0 40" fill="none" stroke="{t["grid"]}" stroke-width="1"/>',
        '  </pattern>',
        '  <radialGradient id="glow" cx="80%" cy="30%" r="75%">',
        f'    <stop offset="0" stop-color="{t["accent"]}" stop-opacity=".13"/>',
        f'    <stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/>',
        '  </radialGradient>',
        '  <clipPath id="frame"><rect x="1" y="1" width="1278" height="418" rx="24"/></clipPath>',
        '</defs>',
        '<g clip-path="url(#frame)">',
        f'<rect width="1280" height="420" fill="{t["bg"]}"/>',
        '<rect x="760" width="520" height="420" fill="url(#grid)"/>',
        '<rect width="1280" height="420" fill="url(#glow)"/>',
        f'<path d="M56 98 H1224" stroke="{t["border"]}"/>',
        f'<circle cx="65" cy="58" r="5" fill="{t["accent"]}"/>',
        label(83, 64, "MIMICX12 / DEVELOPER'S NOTEBOOK", size=17, fill=t["muted"], family=MONO),
        label(1224, 64, "01 — PROFILE", size=16, fill=t["muted"], family=MONO, extra='text-anchor="end"'),
        label(56, 212, "mimicx12", size=102, fill=t["text"], family=MONO, extra='font-weight="700" letter-spacing="-6"'),
        label(61, 265, "Изучаю разработку — от кода до данных.", size=26, fill=t["muted"]),
    ]

    for x, width, text in [(60, 118, "Python"), (190, 92, "C++"), (294, 176, "PostgreSQL")]:
        parts.extend([
            f'<rect x="{x}" y="315" width="{width}" height="43" rx="10" fill="{t["accent_bg"]}" stroke="{t["border"]}"/>',
            label(x + width / 2, 343, text, size=19, fill=t["accent"], family=MONO, extra='text-anchor="middle"'),
        ])

    parts.extend([
        f'<path d="M767 138 V337" stroke="{t["border"]}"/>',
        f'<rect x="819" y="139" width="405" height="179" rx="14" fill="{t["panel"]}" stroke="{t["border"]}"/>',
        f'<path d="M819 180 H1224" stroke="{t["border"]}"/>',
        f'<circle cx="840" cy="160" r="4" fill="{t["accent"]}"/>',
        f'<circle cx="855" cy="160" r="4" fill="{t["muted"]}" opacity=".5"/>',
        f'<circle cx="870" cy="160" r="4" fill="{t["muted"]}" opacity=".25"/>',
        label(1203, 165, "learning.cpp", size=13, fill=t["muted"], family=MONO, extra='text-anchor="end"'),
        label(843, 214, "while (learning) {", size=23, fill=t["blue"], family=MONO),
        label(868, 249, "build();", size=23, fill=t["accent"], family=MONO),
        label(868, 282, "improve();", size=23, fill=t["code"], family=MONO),
        label(843, 307, "}", size=20, fill=t["blue"], family=MONO),
        label(1021, 356, "commit → learn → repeat", size=16, fill=t["muted"], family=MONO, extra='text-anchor="middle"'),
        '</g>',
        f'<rect x="1" y="1" width="1278" height="418" rx="24" fill="none" stroke="{t["border"]}" stroke-width="2"/>',
    ])
    return document(
        1280, 420,
        "mimicx12 — от кода до данных",
        "Изучаю разработку. Python, C++ и PostgreSQL. Пишу код, учусь и улучшаю свои проекты.",
        "\n".join(parts),
    )


def stack(theme):
    t = THEMES[theme]
    tools = [
        ("Py", "Python", "скрипты", t["blue"]),
        ("++", "C++", "основы и память", t["blue"]),
        ("db", "PostgreSQL", "данные и запросы", t["accent"]),
        ("git", "Git", "версии и история", t["accent"]),
        ("/", "FastAPI", "первые API", t["accent"]),
    ]
    parts = []
    for index, (symbol, name, description, color) in enumerate(tools):
        x = index * 258
        parts.extend([
            f'<rect x="{x + 1}" y="1" width="246" height="114" rx="14" fill="{t["panel"]}" stroke="{t["border"]}"/>',
            f'<rect x="{x + 17}" y="21" width="44" height="36" rx="8" fill="{t["accent_bg"]}"/>',
            label(x + 39, 46, symbol, size=19, fill=color, family=MONO, extra='font-weight="600" text-anchor="middle"'),
            label(x + 74, 47, name, size=22, fill=t["text"], extra='font-weight="600"'),
            label(x + 18, 89, description, size=18, fill=t["muted"]),
        ])
    return document(
        1280, 116,
        "Инструменты: Python, C++, PostgreSQL, Git, FastAPI",
        "Изучаю и использую Python для скриптов, C++ для основ программирования, PostgreSQL для данных, Git для версий и FastAPI для первых API.",
        "\n".join(parts),
    )


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        for name, render in [("hero", hero), ("stack", stack)]:
            path = ASSETS / f"{name}-{theme}.svg"
            path.write_text(render(theme), encoding="utf-8")
            print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()