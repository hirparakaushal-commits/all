#!/usr/bin/env python3
"""Build a country money guide: data.yaml + guide.html.j2 -> HTML -> mobile PDF.

Usage:
    python3 build.py switzerland          # builds dist/<slug>-money-guide.pdf
    python3 build.py switzerland --html   # HTML only (fast preview)

Requires: Python (jinja2, pyyaml) and Node with the playwright package (Chromium).
"""
import argparse
import datetime as dt
import pathlib
import sys

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = pathlib.Path(__file__).resolve().parent


def indian_group(n: int) -> str:
    """1234567 -> '12,34,567' (Indian digit grouping)."""
    s = str(abs(int(n)))
    if len(s) <= 3:
        out = s
    else:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        out = ",".join(parts + [tail])
    return ("-" if n < 0 else "") + out


def make_env(country_dir: pathlib.Path, data: dict) -> Environment:
    env = Environment(
        loader=FileSystemLoader([str(country_dir), str(ROOT / "templates")]),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
        autoescape=False,
    )
    rate = float(data["fx"]["rate"])

    def chf(x, decimals=None):
        x = float(x)
        if decimals is None:
            decimals = 0 if abs(x - round(x)) < 1e-9 else 2
        return f"CHF {x:,.{decimals}f}"

    def rupees(x):
        return "₹" + indian_group(round(float(x)))

    def inr(x_chf):
        return rupees(float(x_chf) * rate)

    env.filters.update(chf=chf, rupees=rupees, inr=inr, ig=indian_group)
    # asset: brand fonts, logo and pack shots, as a path relative to dist/
    env.globals.update(rate=rate, now=dt.date.today(), asset=data["brand"]["asset"])
    return env


def build(slug: str, html_only: bool = False) -> pathlib.Path:
    country_dir = ROOT / "countries" / slug
    data = yaml.safe_load((country_dir / "data.yaml").read_text(encoding="utf-8"))
    env = make_env(country_dir, data)
    html = env.get_template("guide.html.j2").render(**data)
    out_dir = ROOT / "dist"
    out_dir.mkdir(exist_ok=True)
    html_path = out_dir / f"{slug}-money-guide.html"
    html_path.write_text(html, encoding="utf-8")
    print(f"HTML  -> {html_path}")
    if html_only:
        return html_path

    import subprocess

    pdf_path = out_dir / f"{slug}-money-guide.pdf"
    # Pages carry their own footer; render_pdf.js fails the build if any page overflows.
    subprocess.run(["node", str(ROOT / "render_pdf.js"), str(html_path), str(pdf_path)], check=True)
    print(f"PDF   -> {pdf_path}")
    return pdf_path


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--html", action="store_true")
    a = ap.parse_args()
    if not (ROOT / "countries" / a.slug).is_dir():
        sys.exit(f"No such country folder: countries/{a.slug}")
    build(a.slug, a.html)
