# Travel guides (lead magnet)

Free country money guides for Indian travellers, delivered on WhatsApp from Meta click-to-WhatsApp ads.

- `countries/<slug>/data.yaml`: every price, rate and source for one country.
- `countries/<slug>/guide.html.j2`: the guide's chapters, using the shared components.
- `templates/`: page design (`base.html.j2`) and reusable components (`macros.html.j2`).
- `build.py`: renders HTML and a 540 x 960 px (9:16) mobile PDF into `dist/`.
- `TEMPLATE.md`: the structure, research checklist and QA list for new countries.

## Build

```bash
pip install jinja2 pyyaml          # Python side
npm install playwright             # Node side (Chromium), if not already available
python3 build.py switzerland       # -> dist/switzerland-money-guide.pdf
```

Change a price in `data.yaml` and rebuild: the INR conversions, savings math, cover figure and budget all update.

## New country

Copy `countries/switzerland/` to `countries/<slug>/`, then follow `TEMPLATE.md`.

The brand name and WhatsApp number in `data.yaml` are placeholders.
