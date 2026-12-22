# Flynn's Heating Services website

Concept website for Flynn's Heating Services (John Flynn Heating & Plumbing), Castlepark, Ballydangan, Athlone. John does oil, gas and solid fuel heating for homes and businesses across Roscommon, Westmeath and Galway.

**Live concept preview:** https://mervinilyaz.com/previews/flynns-heating-services/

**Idea:** a thermal camera. Heating faults are invisible until you see them in heat: sludge shows up as a radiator that's hot at the top and cold at the bottom, and a leak shows up as a warm patch on a floor. The whole site uses a thermal camera's colour scale, from deep violet (cold) to white-hot. The headline is **"Cold house? Ring John."**

**The problem it's built around:** when the heating goes, people ring four plumbers and get no answer, a callback that never comes, or "next week". So everything on the page leads to one of two things: ring John, or send him a **fault report** that lands on his phone as one WhatsApp or text with everything he needs, even when he's under a boiler and can't answer.

The research is in [`docs/research.md`](docs/research.md): the business facts and where each one came from, what people go through when their heating fails (boards.ie threads, the trades shortage, Storm Éowyn), Census 2022 heating figures for the three counties, the grants, and a full source list.

## What's in it

```
index.html              the page
privacy.html            privacy page
css/styles.css          all styles (self-hosted fonts, no frameworks)
js/config.js            THE ONLY FILE TO EDIT: contact details, hours, switches, reviews
js/main.js              thermal camera, problem checker, house diagram, map, fault report
assets/                 fonts (with their licences), favicons, social share image
brand/                  the logo: SVG and PNG in every version, the brand sheet, and the script that draws it
docs/research.md        research, sources, and what each finding changed on the site
tools/build-preview.js  bundles everything into one file: preview/flynns-heating-preview.html
tools/og-card.html      source for assets/og-image.jpg (screenshot it at 1200 x 630)
TODO.md                 questions for John and the launch checklist
```

No build step and no dependencies. Open `index.html` through any web server, or push to GitHub Pages.

## The page, top to bottom

1. **Hero:** "Cold house? Ring John." Live open/closed status in Irish time. Call and "Tell John what's wrong" buttons. Beside it, a **thermal camera** that cycles through four faults: a radiator full of sludge, a warm patch on the floor from a hidden leak, a cylinder that only heats at the top, and a stone-cold oil boiler. Move a mouse or finger over the picture and the readout shows the temperature at that point. Each scene links to the service that fixes it.
2. **Sound familiar?** A phone's recent calls: no answer, on hold, voicemail full, "next week". Below them, the fault report arriving on WhatsApp. Then three answers: one message with everything in it, the right parts on the first visit, a price before the work.
3. **Problem checker:** 12 common faults (no heat, no hot water, ran out of oil, cutting out, cold at the bottom, cold at the top, noises, leaks, won't start after a power cut, stopped in a hard frost, a smell of oil or fumes, stove or back boiler trouble). For each: what it usually is, what's safe to check, when to stop and ring, and what John does. "Send this to John" opens the fault report with that problem ticked. A gas warning with the Gas Networks Ireland number.
4. **Local:** 56% of Roscommon homes heat with oil, and 1 in 5 burn turf (Census 2022). "Written for the houses around here."
5. **Services:** a cutaway house with 8 numbered parts (tank, boiler, cylinder, leak, stove, radiators, underfloor, solar). Tapping a part opens its service below, and the other way round.
6. **Power flushing:** the signs, what John does, and a before/after thermal slider.
7. **Boiler servicing:** why September, "Remind me next year" (adds a yearly reminder to the visitor's own calendar, nothing sent), and a service docket listing what a typical oil service covers, with a carbon monoxide alarm tip.
8. **Sorting it for someone else:** for sons and daughters in Dublin or Galway sorting heating for a parent. Then grants in plain English: no SEAI grant for oil or gas boilers, the council's Housing Aid for Older People grant, and SEAI heat pump grants.
9. **How it works:** four steps, from a cold house to warm again.
10. **About John:** over twenty years, oil, gas and solid fuel, free on-site quotes, homes and businesses. RGI, OFTEC and insurance badges appear once they're filled in.
11. **Reviews:** hidden until real reviews are added.
12. **Areas:** "Do you cover my area?" checker (town names and Eircode areas), a heat map around Ballydangan with the Shannon, the Suck and Lough Ree, and every town by county.
13. **FAQ:** 10 questions, plus RGI and payment questions that appear once those are filled in.
14. **Contact:** the number, big. Hours, landline, and live open/closed status.
15. **Footer** with the Gas Networks Ireland 24-hour number. On phones, a bar at the bottom with Call, WhatsApp and Report a fault.

### The fault report

Three short steps in a pop-up (a bottom sheet on phones):

1. What's happening (pick all that apply) and how urgent it is
2. The heating: fuel, boiler make, rough age, any light or code
3. Name, mobile, where the house is, and an "I'm booking for someone else" switch for a parent or tenant's details

It then opens WhatsApp or text with the message typed out, ready for the visitor to add a photo of the boiler and send. Nothing is stored on the site. In preview mode it shows the message instead of sending it.

## The logo

A flame cut by a wave: heating above the line, plumbing below it, coloured on the same thermal scale as the site. Open `brand/flynns-brand-sheet.html` to see every version, the colours, and how it looks on the van, a business card, Facebook and the site.

- `brand/svg/` outlined SVGs (no fonts needed): main logo for light and dark backgrounds, stacked, mark only, one-colour black and white, app icon
- `brand/png/` the same as transparent PNGs, plus a 1080 px Facebook/WhatsApp profile picture
- `brand/source/build_logo.py` redraws the SVGs from the site's fonts (`pip install fonttools brotli uharfbuzz`)

## Editing

Everything John might change is in `js/config.js`: phone numbers, WhatsApp, hours, credentials, prices, payment, photo, reviews. Anything left empty is hidden on the page, so there are never dead buttons or made-up details. Everything marked `CONFIRM` needs checking with John first (see `TODO.md`).

## Before launch

See the checklist in [`TODO.md`](TODO.md). In short: confirm the details with John, set `previewMode` to `false` (the concept banner is already off), remove the `noindex` lines, and make the share image URL absolute once the site has its address.

## Single-file preview

```
node tools/build-preview.js
```

Writes `preview/flynns-heating-preview.html` with fonts, styles and scripts inlined, so the concept can be sent as one file. Set `PRIVACY_URL` to point its privacy link at a hosted copy:

```
PRIVACY_URL=https://mervinilyaz.com/previews/flynns-heating-services/privacy.html node tools/build-preview.js
```

## Notes

- Fonts: Bricolage Grotesque (headings), Manrope (text) and Martian Mono (labels), self-hosted under the SIL Open Font License (licences in `assets/fonts/`).
- The thermal pictures are drawings, not photos. An SVG filter maps grey shapes onto the thermal colour scale. The temperatures shown are illustrative.
- Respects reduced motion (no autoplay, no animations), works without JavaScript (all checker answers and towns are visible), and passes WCAG AA contrast on all text.
- No cookies, no trackers, no third-party requests.
