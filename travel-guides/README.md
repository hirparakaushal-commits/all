# Travel guides (lead magnet)

Free country money guides for Indian travellers: Surtiflavour's lead magnet, delivered on WhatsApp from Meta click-to-WhatsApp ads. Each guide makes food a headline saving (one ready meal a day from your bag) without selling.

- `countries/<slug>/data.yaml`: every price, rate and source for one country.
- `countries/<slug>/guide.html.j2`: the guide's chapters, using the shared components.
- `templates/`: the Surtiflavour page design (`base.html.j2`), components (`macros.html.j2`) and sticker illustrations (`illustrations.html.j2`).
- `brand/surtiflavour/`: Zigwo, Plus Jakarta Sans and Caveat fonts, logos, pack shots.
- `tests/`: math and layout tests (`python3 -m pytest tests/`).
- `build.py`: renders HTML and a 540 x 960 px (9:16) mobile PDF into `dist/`. `render_pdf.js` fails the build if any page overflows or a font or image fails to load.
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

Brand details (name, WhatsApp, website, store count) live under `brand:` in `data.yaml`.
