"""Tests for the guide build: number formatting, the food math, and a full render.

Run: python3 -m pytest tests/
"""
import pathlib
import re
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

DATA = yaml.safe_load((ROOT / "countries/switzerland/data.yaml").read_text(encoding="utf-8"))


def test_indian_grouping():
    assert build.indian_group(999) == "999"
    assert build.indian_group(1000) == "1,000"
    assert build.indian_group(199293) == "1,99,293"
    assert build.indian_group(12345678) == "1,23,45,678"
    assert build.indian_group(-26922) == "-26,922"


def test_food_math_matches_brief():
    """2 people, 7 days, 1 meal a day from the bag vs a budget restaurant: at least ₹20,000."""
    fp, rate = DATA["food_plan"], DATA["fx"]["rate"]
    meals = fp["people"] * fp["nights"]
    headline = meals * (fp["compare"][fp["headline"]]["chf"] * rate - fp["pack_inr"])
    low = meals * (fp["compare"][0]["chf"] * rate - fp["pack_inr"])
    assert meals == 14
    assert 20000 <= headline <= 30000
    assert low > 15000  # even against a supermarket canteen it is a real saving


def test_swiss_packs_are_dairy_free_by_name():
    banned = ("cheese", "paneer", "butter", "ghee", "cream", "milk", "tea", "halw", "gotal")
    for p in DATA["food_plan"]["swiss_ok"]:
        assert not any(b in p["name"].lower() for b in banned), p["name"]
        assert (ROOT / "brand/surtiflavour/img/packs" / f'{p["img"]}.webp').exists(), p["img"]


def test_brand_assets_present():
    for rel in ["fonts/zigwo.woff2", "fonts/plus-jakarta-sans-latin-400-normal.woff2",
                "fonts/caveat-latin-700-normal.woff2", "img/logo.webp", "img/logo_white.webp"]:
        assert (ROOT / "brand/surtiflavour" / rel).exists(), rel


def test_full_build_passes_layout_check():
    out = subprocess.run([sys.executable, str(ROOT / "build.py"), "switzerland"],
                         capture_output=True, text=True, cwd=ROOT)
    assert out.returncode == 0, out.stdout + out.stderr
    assert "Layout check passed" in out.stdout
    html = (ROOT / "dist/switzerland-money-guide.html").read_text(encoding="utf-8")
    assert "Surtiflavour" in html and "Safar Smart" not in html
    assert "₹26,922" in html  # the headline food saving appears in the guide
    assert html.count('class="page') >= 35
    assert not re.search(r"\bSurti flavou?r\b", html), "brand is one word"
