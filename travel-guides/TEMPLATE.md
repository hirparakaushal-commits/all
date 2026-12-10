# Country Money Guide: the template

Every country guide follows the same 17-chapter structure, the same research standard and the same QA pass. Switzerland (`countries/switzerland/`) is the reference build. To make a new country, copy that folder, then work through this file top to bottom.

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
| Cover | Title, savings promise (computed), edition, verified date | Savings figure pulled from the math, never typed by hand |
| What's inside | Clickable chapter list, how to read prices | FX rate and source; note on any price changes in force |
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
| 09 Food | Hidden non-veg table, label decoder, supermarket plan, named veg/Jain places with addresses, Jain section, phrases, two full-page show-the-waiter cards | Local language + pronunciation |
| 10 Free | Free things by city | |
| 11 Itinerary | Day-by-day plan with per-day costs that add up to the chapter 6 total | |
| 12 Budget | Smart vs typical per person, assumptions, family-of-4 hidden charges | |
| 13 Scams | 12 to 15 traps, each with risk level and fix | Embassy advisories |
| 14 Safety | Emergency numbers, Indian embassy contacts, lost passport steps, insurance checks | Verify embassy numbers on the embassy site |
| 15 Rules | Etiquette and fineable rules table | |
| 16 Packing | Banned food from India (destination customs), plug type, carry/leave lists | |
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
- Never invent testimonials or stories. First-person lines are not allowed in the guide.
- Name brands only as facts; no affiliate links unless disclosed.

## QA before shipping

- [ ] `python3 build.py <slug>` builds with no errors (StrictUndefined catches missing data).
- [ ] Page through the PDF at phone size: no orphan headings, no cut tables, show-cards on their own pages.
- [ ] Day costs in chapter 11 add up to the chapter 6 total; scoreboard total matches the cover.
- [ ] Spot-check 10 prices against sources.
- [ ] Every restaurant still open (Google Maps, reviews in the last 3 months).
- [ ] Embassy phone numbers checked on the embassy site.
- [ ] Update hook page references (pass math page, food card page, budget page) in the ad doc.
