# Country Money Guide: the template

Every country guide follows the same 17-chapter structure, the same research standard, the same Surtiflavour design system and the same QA pass. Switzerland (`countries/switzerland/`) is the reference build. To make a new country, copy that folder, then work through this file top to bottom.

The guides are **lead magnets for Surtiflavour**. Food is a headline money lever in every guide (one ready meal a day per person from your bag), presented as a helpful option with open math, never as a sales pitch.

## Design system (do not improvise)

Taken from the brand guide and the live surtiflavour.com theme. All of it lives in `templates/base.html.j2`; fonts, logo and pack shots live in `brand/surtiflavour/`.

| Element | Rule |
| --- | --- |
| Colour | Yellow `#FCE500` leads, black supports, green `#1eb473` only for money saved, red `#e00000` only for the one action (the WhatsApp button). Cream `#FBF7E4` tiles. |
| Type | Zigwo uppercase for headings, Plus Jakarta Sans for body, Caveat for at most one handwritten note per page. |
| Shapes | Sticker cards: 2px black outline, hard black shadow. Traps get the yellow-black hazard stripe. |
| Pictures | Flat sticker illustrations from `templates/illustrations.html.j2` (thick black line, brand fills); real pack shots only on food pages. |
| Pages | Fixed 540 x 960 phone pages, one idea per page. `render_pdf.js` fails the build if anything overflows. |
| Voice | Hindi or Hinglish kicker on chapter tags ("Paisa yahan bachta hai", "Wahan khaoge kya?"), plain English body. "Surtiflavour" one word. Always "10 minutes". No medical claims, no discounts. |

## The food lever (every country)

1. Compare one meal from your bag (`food_plan.pack_inr`, the low end of the brand's ₹250-300 a meal) with three local options: supermarket canteen, budget restaurant (the headline) and Indian restaurant. Source each local price.
2. Headline = 2 people x trip days x 1 meal a day against the budget restaurant. Show the low and high cases next to it.
3. **Check the destination's customs rules for food from India before naming any pack.** List only packs whose ingredient lists on surtiflavour.com are free of whatever is banned (for Switzerland and the EU: milk products and animal fats, so no butter, cheese, paneer, cream, ghee or milk). Record the list in `food_plan.swiss_ok` (rename per country) and the leave-at-home list in `food_plan.stay_home`.
4. Say honestly that cooking in an apartment kitchen also saves money; packs win when there is no kitchen, time or energy.

## The promise every guide must keep

A reader should feel the guide is worth ₹5,000 to ₹10,000. That means:

- **Specific, not generic.** Named places, street addresses, exact prices with dates, the exact words to say.
- **Money math shown.** Every savings claim has a worked example a reader can check.
- **Protection.** Every trap, fine, scam and emergency step a first-timer would not know.
- **Indian context.** Visa from India, flights from Indian cities, INR conversions (Indian digit grouping), RBI and card rules, veg and Jain food, what Indian customs and the destination's customs allow.
- **Sourced and dated.** Every price comes from a page that was opened, listed in the Sources chapter, with the verification date on the cover.

## Structure (keep the order)

| Part | Content | Must include |
| --- | --- | --- |
| Cover | Logo, title, couple-savings sticker (computed), edition, verified date | Savings figure pulled from the math, never typed by hand |
| Hello + What's inside | Why this guide exists, who made it, honesty promise, icon legend; tile contents with live page numbers | FX rate and source |
| 12 decisions | One-page cheat sheet with per-person savings | Each row links to its chapter |
| Savings scoreboard | Bar chart of same-trip savings, totals, method note | Only avoidable mistakes count; comfort choices excluded |
| 01 Plan | Month-by-month price/season table, trip length, route map | Indian school holidays and Diwali effect |
| 02 Visa | Fees in INR, timeline, checklist, refusal mistakes, slot tips, scams, add-ons to skip | Official embassy and VFS sources |
| 03 Flights | Direct carriers, fare range, booking rules, airport arrival | Fare data with dates |
| 04 Money | Card markup math, zero-markup options, DCC warning, cash limits (RBI USD 3,000), tax refund | Local VAT refund threshold and procedure |
| 05 Phone | eSIM vs roaming with prices, coverage traps, apps to install | |
| 06 Transport | The pass decision: options table, leg-by-leg math, decision flow, break-even test | The biggest money chapter. Compare against the cheapest pass option, not a strawman |
| 07 Attractions | Paid attractions table with discounts, which to choose, playbook for the headline attraction, health/safety | |
| 08 Stay | Price bands, best-value bases, guest/city cards, booking rules | Tourist tax |
| 09 Food | Opener (eat out vs bag), food math table, what customs allows (dairy-free pack shots), hot water and plug, hidden non-veg, label decoder, named veg/Jain places, Jain checklist, phrases, two full-page waiter cards | Customs rule for food from India; local language + pronunciation |
| 10 Free | Free things by city | |
| 11 Itinerary | Day-by-day plan with per-day costs that add up to the chapter 6 total | |
| 12 Budget | Smart vs typical per person, assumptions, family-of-4 hidden charges | |
| 13 Scams | 12 to 15 traps, each with risk level and fix | Embassy advisories |
| 14 Safety | Emergency numbers, Indian embassy contacts, lost passport steps, insurance checks | Verify embassy numbers on the embassy site |
| 15 Rules | Etiquette and fineable rules table | |
| 16 Packing | Banned food from India (destination customs), plug type, carry/leave lists, the food pouch | |
| 17 Countdown | 6 months out to the day itself | |
| Sources | Grouped list of every page opened, independence disclaimer | |
| End card | WhatsApp CTA, next guides | |

## Research checklist (per country)

1. FX rate (Wise mid-market) and date.
2. Visa: fee and service charge from the VFS/BLS one-pager for India; embassy procedure page.
3. Flights: Skyscanner India destination page; airlines flying non-stop.
4. Transport: official pass price list, point-to-point fares for each itinerary leg, any fare changes announced.
5. Attractions: official price pages for every paid attraction in the itinerary, with pass discounts.
6. Accommodation and food price bands from a dated budget guide.
7. Food: vegetarian society notes (rennet, stock, gelatine), named restaurants (HappyCow, Tripadvisor, local guides), ISKCON/temple meals, supermarket brands and labels.
8. Customs: destination's food rules for travellers from India (dairy, meat).
9. Safety: Indian embassy advisories and emergency contacts; local emergency numbers; common scams.
10. Tourism board research on Indian visitors (share of first-timers, seasons) for the hooks and the intro.

Record every number in `data.yaml`. Every page opened goes in `sources:`.

## Writing rules

- Lead every chapter with the point and the money at stake (chapter `save` chip).
- Sentences under 25 words. Plain English. No hype words.
- Mark any fare not confirmed on an official list with ≈.
- Never invent testimonials or stories. Customer first-person lines are not allowed; the brand speaks as "we" only on the hello page, the food fair-play note and the end card.
- Name brands only as facts; no affiliate links unless disclosed.

## QA before shipping

- [ ] `python3 build.py <slug>` builds with no errors (StrictUndefined catches missing data) and prints "Layout check passed".
- [ ] `python3 -m pytest tests/` passes.
- [ ] Contact sheet (`pdftoppm -r 40 -png` + `montage`) looks balanced: no near-empty pages, no crowded ones.
- [ ] Every pack named in the food chapter re-checked against its ingredient list on surtiflavour.com.
- [ ] Day costs in chapter 11 add up to the chapter 6 total; scoreboard total matches the cover.
- [ ] Spot-check 10 prices against sources.
- [ ] Every restaurant still open (Google Maps, reviews in the last 3 months).
- [ ] Embassy phone numbers checked on the embassy site.
- [ ] Update hook page references (pass math page, food card page, budget page) in the ad doc.
