# Flynn's Heating Services: research notes

Checked December 2026. Everything on the site comes from the sources below. Where sources disagree, or a detail rests on one listing, the site either leaves it out or keeps it behind a setting in `js/config.js`, and it's listed in `TODO.md` to confirm with John.

The directory pages themselves (Golden Pages, Facebook, Google) couldn't be opened from the build environment, so these details come from search results that quote those pages, cross-checked across several listings.

---

## 1. The business

| Detail | Value | Source |
|---|---|---|
| Names used | Flynn's Heating Services (Google); John Flynn Heating & Plumbing (Golden Pages and most directories); Flynn's heating and plumbing services (Facebook) | Google, Golden Pages, Facebook, Cylex, Huubr |
| Owner | John Flynn | All listings |
| Base | Castlepark, Ballydangan, Athlone. One listing says Ballydangan Business Park. | Facebook, Golden Pages, Infobel |
| County | Ballydangan is a townland in **Co. Roscommon** (parish of Moore, barony of Moycarn), about 15 km south-west of Athlone, near Taughmaconnell. Directories file it under Co. Westmeath because of the Athlone postal address. | townlands.ie, myhome.ie, daft.ie |
| Area served | Westmeath, Galway and Roscommon | Golden Pages ("comprehensive service … for over twenty years") |
| Experience | Over twenty years | Golden Pages |
| Customers | Domestic and commercial | Golden Pages |
| Mobile | **087 226 0291** (+353 87 226 0291) | Google listing (found by the client), Houzz, several directories |
| Landline | (090) 640 6089 on most listings; (090) 964 2576 on one older listing | Cylex, Tellows, Huubr, irelands-advisor |
| Hours | Mon to Fri 8:00 to 17:30. Saturday 8:00 to 14:30 on one listing, 13:00 or "half day" on others. Sunday closed. | Tellows, Infobel, find-open-now |
| Quotes | Free on-site, no-obligation quotation | Golden Pages |
| Email | A Gmail address appears on Our.ie. Unverified, so not used. | Our.ie |
| Website | A Golden Pages mini-site: flynnsheatingandplumbing.goldenpages.ie | Ocat, Golden Pages |
| Rating | 3.9 from 7 ratings on LocallyIrish and Infobel (both fed by Google). No review text found. Golden Pages, Huubr and IrelandYP show none. | LocallyIrish, Infobel |

### Services listed

| Service | Where it's listed | On the site |
|---|---|---|
| Boiler servicing (oil, gas, solid fuel) | Golden Pages, Facebook, Our.ie | Yes |
| Boiler repairs and breakdowns | Facebook, Golden Pages ("emergency repairs") | Yes |
| New boiler installation | Our.ie | Yes |
| Power flushing | Facebook, Golden Pages | Yes, with its own section |
| Leak detection | Directory listings | Yes |
| Underfloor heating | Golden Pages | Yes |
| Solar panels (solar water heating) | Golden Pages | Yes |
| Wood pellet boilers | Golden Pages | Yes, under boilers |
| Heat recovery ventilation, combined heat and power | Golden Pages | Mentioned once, under "Also" |
| Bathroom suite upgrades | Directory listing | Yes, under plumbing |
| Gas work | Listings say "gas" | Shown as a fuel he works on. The Registered Gas Installer badge only appears once his RGI number is added to the config. |
| Heat pumps | Not listed anywhere | Not offered on the site |

### What's on his van

A photo of John's van (older signwriting) shows:

- "Installation, Maintenance & Servicing", "Underfloor Heating", "Bathroom Alterations" and "Gas Boiler Installation & Services".
- **"OFTEC, RGII & SEI Registered"**, with the RGI and OFTEC logos. SEI became SEAI in 2012, so the lettering is old, but it's strong evidence he has been registered for gas and oil. The site still waits for current numbers before it shows any badge.
- A web address ending "...heatingandplumbing.com" and an @eircom.net email, both cut off in the photo. None of the likely domains exist any more (johnflynnheatingandplumbing.com, flynnsheatingandplumbing.com, flynnheatingandplumbing.com and their .ie versions all return no DNS record), so the old site has lapsed.
- "Castlepark, Ballydangan, Athlone, Co. Roscommon" and the older landline, 090 964 2576.
- No logo: just lettering and the two certification marks. The new logo in `brand/` was made for him from scratch.

### What isn't public

- His RGI (Registered Gas Installer) number. Gas work in Ireland must legally be done by an RGI (Energy (Miscellaneous Provisions) Act 2006; CRU). His van says he's registered, but the site doesn't claim it until the current number is confirmed.
- Whether 087 226 0291 is on WhatsApp.
- Call-out charges, service prices, payment methods.
- Whether he does out-of-hours call-outs. Listings say "emergency repairs" but nothing about evenings or weekends, so the site never says 24/7.
- Any review text. Nothing is quoted.
- Photos of John or his work.

---

## 2. Where he works: the houses around Ballydangan

**Oil heats most of them.** Census 2022, main central heating fuel:

| County | Oil | Peat (turf) |
|---|---|---|
| Roscommon | 56.3% | 20.4%, the highest in the country |
| Galway County | 57.1% | 17.6% |
| Westmeath | 50.3% | 13.5% |

Sources: CSO Census 2022 (dataset via WDC summary report and CSO SDG 7 release), Liquid Gas Ireland analysis.

What that means for the site:
- Most heating websites are written for city gas combi boilers. Around Athlone, the typical house has an oil boiler (often in a back kitchen, utility or outside housing), a tank in the garden, and a good share have a stove or back boiler burning turf. The copy talks about oil first and treats solid fuel as normal, not an afterthought.
- Natural gas is available in Athlone town and Ballinasloe, so gas still gets a mention.

**Storms take the heat with the power.** After Storm Éowyn (24 January 2025), parts of Roscommon and north Galway were without electricity for over two weeks. One Roscommon household had no power or water for 18 days, because the well pump needs electricity. People described their houses as "like an ice box". An oil boiler needs electricity to run, so a power cut means no heating even with a full tank. (Irish Times, 28 January, 5 and 10 February 2025; RTÉ, 8 February 2025.)

---

## 3. What people go through

### Getting someone to come out at all

- **Plumbers are scarce.** Plumbers and pipe fitters are on the European Labour Authority's list of shortage occupations in Ireland (2023). In May 2025 the Irish Times reported a "substantial" lack of plumbers and other trades; over 90% of Hardware Association Ireland members said projects were being postponed or abandoned for want of tradespeople.
- **"Next week," then nothing.** The same complaint runs through boards.ie threads from 2008 to 2025:
  - "Any plumber I've dealt with locally will tell you they're very busy but swear they'll be up next week… then nothing." (Nov 2025)
  - Someone rang four plumbers to get a boiler serviced; they were "either too busy or don't bother replying". (Sept 2024)
  - An engineer kept promising to come back to finish a job and never did; a promised callback "never came".
- **Faults left behind.** One plumber told a homeowner that a fault found at a big-company service hadn't been fixed, and that "this wasn't the first time": boilers get shut down without the fault being resolved. (boards.ie, 2024)
- **What people value instead:** someone who rings before they arrive (praised in the same threads), turns up when they said, and finishes what they start.

### When the heating actually goes

- **It goes when it's coldest.** Boilers work hardest in the cold, so worn parts fail in the coldest week, which is the week everyone else is ringing too.
- **Running out of oil.** A dry tank lets air into the line. Even after a delivery the burner often won't light until the line is bled, and the filter can be blocked with sediment from the bottom of the tank. (Heating forums, boards.ie.)
- **The reset button.** Pressing it again and again can soak the combustion chamber with unburnt oil, which is a mess and a hazard, and some controls go into a harder lockout after two presses. The advice from heating engineers: press it once, and if it doesn't fire, stop and tell the engineer how many times it was pressed. (heatinghelp.com engineers' forum.)
- **Frozen condensate pipe.** In a hard frost, the small plastic pipe from a condensing boiler to the drain can freeze, and the boiler shuts itself down. (Extra.ie, December 2025.)
- **Gas smell.** Gas Networks Ireland's 24-hour emergency line is **1800 20 50 50**, whoever your supplier is. Don't switch anything electrical on or off, no flames, open windows and doors, ring from outside. (gasnetworks.ie.)
- **Carbon monoxide.** A yearly service includes a flue gas (combustion) test; a CO alarm costs about €20. (Bord Gáis service terms; plumbing trade guidance.)

### The slow problems people live with

- **Radiators warm at the top, cold at the bottom.** Usually sludge (iron oxide) settling in the bottom of the radiator. Cold at the top is usually air, and bleeding fixes it. Slow-to-warm systems, cold patches and boiler noise ("kettling") are the classic signs a power flush may help. (Bord Gáis Energy; Which? Trusted Traders guide.) A flush doesn't fix everything, so it's worth having someone check first.
- **Bills creeping up** as an older boiler gets less efficient.
- **The annual service gets skipped.** Most manufacturers say once a year. Typical 2025/26 prices for an oil service are around €100 to €160, more where the nozzle and flexible oil lines are replaced (trade price guides). **No prices on the site** until John gives his.

### Sorting it for someone else

- Many older people in the area live alone, and the heating is often arranged by a son or daughter who lives elsewhere.
- **Housing Aid for Older People** (local council grant, generally over-66s) covers heating repairs. It requires **a report from a heating contractor** on the condition of the existing system. (gov.ie; Wexford, Limerick and Dublin council pages.) Since December 2024 councils have been told not to fund replacing oil and gas burners under the scheme, so repair is the main route. (TheJournal.ie, Dec 2024 and Feb 2025.)
- ALONE's support line for older people: 0818 222 024, 8am to 8pm, seven days.

### Grants, in plain terms

- **SEAI doesn't grant new oil or gas boilers.**
- SEAI heat pump grants exist, with a boiler-scrappage payment when a heat pump replaces fossil heating. The amounts changed during 2026 and sources disagree (€12,500 vs €14,500 for a house), so **the site doesn't print amounts** and links to seai.ie. John doesn't list heat pumps, so the site doesn't offer them.

---

## 4. Other local options (for positioning)

- "Emergency Plumber Athlone" (090 664 1014) runs a template-style site with 24/7 claims, area pages for Ballinasloe, Moate, Roscommon and Ballymahon, and a self-reported "5.0 from 100+ reviews". It looks like a lead-generation site rather than a named local person.
- Bord Gáis and similar big-company service plans: reliable on arrival times according to forum users, but impersonal, and gas-focused.

The gap: **a named, local, long-established heating man who works on oil, gas and solid fuel**, with a way to reach him that doesn't depend on him picking up the phone mid-job.

---

## 5. How the site uses this

| Finding | On the site |
|---|---|
| People can't get anyone to answer or come back | Hero and the "Sound familiar?" call log: the frustration in their words. The **fault report** lets someone send everything in one message (problem, fuel, boiler, photo, where), so John can read it between jobs and reply with a time. |
| "Didn't have the part, never came back" | The fault report asks for fuel type, boiler make and age, and fault lights, and prompts for a photo, so he can bring the right parts. |
| Most local homes are on oil; turf is common | Oil first in the copy, the "out the country" section, solid fuel and back boilers as a normal service. |
| Running out of oil, the reset button | The problem checker: "Ran out of oil" and "Boiler keeps cutting out", with the press-it-once advice. |
| Sludge and cold radiators | Power flushing section with the thermal before-and-after. |
| Gas smell, CO | Safety strip in the problem checker; gas emergency number in the footer. |
| Storms and power cuts | "After a power cut" in the problem checker. |
| Sorting it for a parent | "Booking for someone else" in the fault report, and the Housing Aid for Older People note in Grants. Whether John writes the contractor's report is a TODO. |
| Annual service skipped | "Add a service reminder": downloads a calendar reminder for next September, no sign-up. |
| Grants confuse people | Grants in plain terms, no amounts, link to seai.ie and the council. |

## Sources

- Golden Pages listing: https://www.goldenpages.ie/flynn-john-heating-plumbing-ballydangan/
- Golden Pages mini-site (via Ocat): https://ocat.ie/flynnsheatingandplumbing.goldenpages.ie
- Facebook: https://www.facebook.com/p/Flynns-heating-and-plumbing-services-100077319192618/
- Cylex: https://cylex.ie/p?+plumbing=&f=john+flynn+heating+&id=11010751
- Tellows (hours): https://ie.tellows.net/num/0906406089
- Huubr: https://huubr.com/biz/john-flynn-heating-plumbing-westmeath/
- LocallyIrish, Roscommon: https://locallyirish.ie/plumbing/roscommon
- Our.ie: https://www.our.ie/county-westmeath/athlone/trades/boiler-servicing-athlone/boilerservicingathlone/
- Worksy: https://www.worksy.ie/businesses/c198aa27-01a0-40d9-be2d-b880a3b9f3fe
- Ballydangan townland: https://www.townlands.ie/roscommon/moycarn/moore/ballydangan/ballydangan/
- WDC Census 2022 summary, Western Region: https://westerndevelopment.ie/wp-content/uploads/2023/08/WDC-Census-2022-Summary-Report-for-Western-Region-July-2023-Final-18.07.23.pdf
- CSO SDG 7 (2024): https://www.cso.ie/en/releasesandpublications/ep/p-sdg7/irelandsunsdgs-goal7affordableandcleanenergy2024
- Liquid Gas Ireland, home heating analysis: https://www.lgi.ie/news/lgi-publishes-analysis-of-home-heating-in-ireland/
- Irish Times, Storm Éowyn, Roscommon: https://www.irishtimes.com/ireland/2025/01/28/storm-eowyn-roscommon-reeling-and-counting-the-cost
- Irish Times, 18 days without power: https://www.irishtimes.com/ireland/2025/02/10/roscommon-household-has-power-restored-18-days-after-storm-eowyn
- Irish Times, "like living in an ice box": https://www.irishtimes.com/ireland/2025/01/28/the-house-is-literally-like-living-in-an-ice-box-householders-suffer-after-three-days-without-power
- Irish Times, shortage of tradespeople: https://www.irishtimes.com/ireland/housing-planning/2025/05/28/without-people-to-build-homes-it-wont-happen-construction-workers-decry-shortage-of-tradespeople/
- boards.ie, gas boiler service: https://www.boards.ie/discussion/2058371112/gas-boiler-service
- boards.ie, gas boiler maintenance: https://www.boards.ie/discussion/2058428260/gas-boiler-maintenance
- boards.ie, Firebird airlock: https://www.boards.ie/discussion/2057496093/firebird-90-boiler-airlock
- heatinghelp.com, flooded combustion chamber: https://forum.heatinghelp.com/discussion/comment/1491061/
- Bord Gáis Energy, power flushing: https://www.bordgaisenergy.ie/services/repair/power-flushing
- Bord Gáis Energy, radiators not heating: https://bordgaisenergy.ie/home/services/my-radiators-arent-heating-up
- Extra.ie, freezing pipes and condensate: https://extra.ie/2026/12/13/news/freezing-temperatures-pipes
- Gas Networks Ireland, emergency number: https://www.gasnetworks.ie/gas-safety/emergency-numbers
- CRU, gas works in your home: https://cru.ie/consumer-information/home-safety/gas-works
- gov.ie, Housing Aid for Older People: https://www.gov.ie/en/department-of-housing-local-government-and-heritage/services/housing-aid-for-older-people-grant/
- TheJournal.ie, broken boilers and older people: https://www.thejournal.ie/broken-boilers-change-6576720-Dec2024/
- SEAI grants overview (third party, amounts disputed): https://selectra.ie/energy/guides/schemes/seai-grants-schemes
