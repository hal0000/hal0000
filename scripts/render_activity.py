"""Render the most recent 365 public GitHub contribution days."""

import argparse
import calendar
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET


SOURCE = "https://github-contributions-api.jogruber.de/v4/hal0000?y=last"
WINDOW = 365
WIDTH, HEIGHT = 1080, 248
PADDING = 26
GAP = 4
GRID_TOP = 85


@dataclass(frozen=True)
class Day:
    date: date
    count: int
    level: int


@dataclass(frozen=True)
class Palette:
    start: str
    surface: str
    border: str
    text: str
    accent: str
    levels: tuple[str, ...]


PALETTES = {
    "dark": Palette("#1e3127", "#14201b", "#30453a", "#a7baae", "#94e7ad",
                    ("#263a30", "#315a46", "#3e8861", "#64b980", "#a1e9a7")),
    "light": Palette("#edf5ee", "#f7faf7", "#d0dfd4", "#446050", "#235b3b",
                     ("#e0eae2", "#b3cdb8", "#86b297", "#548963", "#2a6040")),
}


def public_days():
    request = Request(SOURCE, headers={"User-Agent": "hal0000-profile-activity"})
    with urlopen(request, timeout=20) as response:
        payload = json.load(response)
    days = parse_days(payload)
    age = datetime.now(timezone.utc).date() - days[-1].date
    if not timedelta(days=-1) <= age <= timedelta(days=1):
        raise ValueError("The contribution source is out of date.")
    return days


def parse_days(payload):
    rows = payload.get("contributions")
    if not isinstance(rows, list) or len(rows) < WINDOW:
        raise ValueError("The contribution source returned an incomplete calendar.")
    days = []
    for row in rows[-WINDOW:]:
        day = Day(date.fromisoformat(row["date"]), row["count"], row["level"])
        if type(day.count) is not int or day.count < 0:
            raise ValueError("The contribution source returned an invalid count.")
        if type(day.level) is not int or not 0 <= day.level <= 4:
            raise ValueError("The contribution source returned an invalid intensity.")
        if days and day.date != days[-1].date + timedelta(days=1):
            raise ValueError("The contribution source returned non-consecutive dates.")
        days.append(day)
    return days


def render(days, palette):
    total = sum(day.count for day in days)
    offset = (days[0].date.weekday() + 1) % 7
    columns = (len(days) + offset + 6) // 7
    size = (WIDTH - 2 * PADDING - (columns - 1) * GAP) / columns
    svg = ET.Element("svg", {
        "xmlns": "http://www.w3.org/2000/svg",
        "width": str(WIDTH), "height": str(HEIGHT),
        "viewBox": f"0 0 {WIDTH} {HEIGHT}", "role": "img",
        "aria-labelledby": "title description",
    })
    ET.SubElement(svg, "title", id="title").text = "GitHub activity over 365 days"
    ET.SubElement(svg, "desc", id="description").text = (
        f"{total:,} GitHub contributions from {days[0].date} through {days[-1].date}."
    )

    gradient = ET.SubElement(ET.SubElement(svg, "defs"), "linearGradient", {
        "id": "surface", "x1": "0%", "y1": "0%", "x2": "100%", "y2": "100%",
    })
    ET.SubElement(gradient, "stop", {"offset": "0%", "stop-color": palette.start})
    ET.SubElement(gradient, "stop", {"offset": "78%", "stop-color": palette.surface})
    ET.SubElement(svg, "rect", {
        "x": "0.5", "y": "0.5", "width": str(WIDTH - 1), "height": str(HEIGHT - 1),
        "rx": "17", "fill": "url(#surface)", "stroke": palette.border,
    })
    labels = ET.SubElement(svg, "g", {
        "font-family": "system-ui, -apple-system, Arial, sans-serif", "fill": palette.text,
    })

    heading = ET.SubElement(labels, "text", x=str(PADDING), y="53")
    ET.SubElement(heading, "tspan", {
        "fill": palette.accent, "font-size": "51", "font-weight": "650",
    }).text = f"{total:,}"
    ET.SubElement(heading, "tspan", {"dx": "13", "font-size": "24"}).text = (
        "contributions in the past 365 days"
    )

    cells = ET.SubElement(svg, "g")
    last_month_tick = -4
    for index, day in enumerate(days):
        column, weekday = divmod(index + offset, 7)
        x = PADDING + column * (size + GAP)
        y = GRID_TOP + weekday * (size + GAP)
        ET.SubElement(cells, "rect", {
            "x": f"{x:.2f}", "y": f"{y:.2f}", "width": f"{size:.2f}", "height": f"{size:.2f}",
            "rx": "3.2", "fill": palette.levels[day.level], "data-date": day.date.isoformat(),
            "data-count": str(day.count), "data-level": str(day.level),
        })
        starts_month = day.date.day == 1 or (index == 0 and day.date.day < 24)
        if starts_month and last_month_tick + 3 <= column < columns - 1:
            ET.SubElement(labels, "text", {
                "x": f"{x:.2f}", "y": "75", "font-size": "15",
            }).text = calendar.month_abbr[day.date.month]
            last_month_tick = column

    ET.SubElement(labels, "text", {"x": "911", "y": "235", "font-size": "14"}).text = "Less"
    for index, color in enumerate(palette.levels):
        ET.SubElement(svg, "rect", x=str(947 + index * 13), y="226", width="10", height="10",
                      rx="2.2", fill=color)
    ET.SubElement(labels, "text", {"x": "1016", "y": "235", "font-size": "14"}).text = "More"
    return ET.tostring(svg, encoding="unicode") + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    days = public_days()
    rendered = {name: render(days, palette) for name, palette in PALETTES.items()}
    args.output.mkdir(parents=True, exist_ok=True)
    for name, image in rendered.items():
        (args.output / f"activity-{name}.svg").write_text(image, encoding="utf-8")
    print(f"Rendered {len(days)} days through {days[-1].date} in two themes.")


if __name__ == "__main__":
    main()
