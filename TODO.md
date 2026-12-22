# Before this goes live

Everything below is either unconfirmed (it came from directory listings that disagree with each other), or something only John can tell us. Nothing unconfirmed is shown as fact on the site: it's either left out, or it sits behind a switch in `js/config.js` marked `CONFIRM`.

## Questions for John

### Name and contact
- [ ] **Which name does he want on the site?** Google has "Flynn's Heating Services", Golden Pages and his van "John Flynn Heating & Plumbing", Facebook "Flynn's heating and plumbing services". The page title and search data use Flynn's Heating Services, with John Flynn Heating & Plumbing as the alternate name. The new logo reads **Flynn's / Heating & Plumbing**, which fits both. If he'd rather it said "Heating Services", change `DESC` in `brand/source/build_logo.py` and run it again.
- [ ] **Does he like the logo?** See `brand/flynns-brand-sheet.html`. It's in the site header, footer, favicon and share image already.
- [ ] **A web address.** His van shows an old "...heatingandplumbing.com" site that no longer exists. The likely names look free (no DNS record), so registering one, such as flynnsheating.ie or flynnsheatingservices.ie (also no DNS record), is cheap. Check availability with a registrar.
- [ ] **Is 087 226 0291 on WhatsApp?** If not, set `whatsapp: ""` and the WhatsApp buttons disappear. The fault report then goes by text.
- [ ] **Which landline is current?** (090) 640 6089 is on most listings, (090) 964 2576 on an older one and on his van. Or leave it off.
- [ ] **Email address?** Our.ie lists a Gmail address we couldn't verify, and the van has an old @eircom.net one. Only needed if he wants it on the site.
- [ ] **Is the Facebook page still used?** If not, remove the link.

### Hours and call-outs
- [ ] **Saturday hours.** Listings say 2:30pm, 1pm and "half day". The site shows "Mornings" until confirmed.
- [ ] **Emergency and out-of-hours work.** Does he take urgent call-outs, evenings or weekends? The FAQ currently just says to ring him first and send the fault report. If he does take them, the hero and FAQ can say so plainly.
- [ ] **How quickly does he usually get back to people?** If he's happy to commit to something ("same day", "by the evening"), it's the strongest line the site could have. Nothing is promised until he says so.

### Credentials
- [ ] **RGI number** (Registered Gas Installer). His van says "OFTEC, RGII & SEI Registered", so ask for the current number. Gas work in Ireland must legally be done by an RGI. It appears in About and the FAQ once added.
- [ ] **OFTEC registration number** for oil. Also on the van; confirm it's current.
- [ ] **Insurance:** fully insured? Public liability?

### Prices and payment
- [ ] **Price of an oil boiler service**, if he's happy to show it ("From €…"). The local going rate is roughly €100 to €160. Not shown until he gives a figure.
- [ ] **Payment methods:** cash, card, bank transfer, Revolut?

### Services
- [ ] **Housing Aid for Older People:** does he write the heating contractor's report the council needs? If yes, set `haopReports: true`.
- [ ] **Solar:** is it solar thermal (hot water panels), PV, or both? The site says solar water heating.
- [ ] **Heat pumps:** none of his listings mention them. If he does fit them, add a service and update the grants card.
- [ ] **HRV and CHP:** both are on one listing. Does he still do them? They're mentioned in one line only.
- [ ] **Gas:** natural gas, LPG, or both? The fault report offers both.

### The words
- [ ] Is he happy with **"Cold house? Ring John."** as the headline?
- [ ] **"When you ring the number on this page, you get John, not a call centre."** It's his mobile, so it should be true. Check he's comfortable with it.
- [ ] **"He comes back to you"** (How it works, step 2). Only keep this if he does ring everyone back.
- [ ] **Where he's based:** Ballydangan is in Co. Roscommon, but directories say Westmeath because of the Athlone address. The site says "Ballydangan, just outside Athlone on the Roscommon side". Check he's happy with that.
- [ ] Any towns he doesn't go to, or towns missing from the areas list?

### Photos and reviews
- [ ] **A photo of John**, ideally at work or with the van. Without one, the About section shows a JF monogram. Add it as `assets/john.jpg` and set `photo: "assets/john.jpg"`.
- [ ] **Reviews:** his Google listing has 7 reviews (3.9 stars). Ask which he'd like on the site and copy them **word for word** into `reviews` in `config.js`. Never write or tidy up review text. The rating isn't shown on the site.
- [ ] His **Google review link**, for `googleReviewsUrl`.

## Launch checklist

1. Fill in everything above in `js/config.js`.
2. In `js/config.js`, set `previewMode: false` so the fault report opens WhatsApp and text for real. (`conceptBanner` is already off.)
3. Remove `<meta name="robots" content="noindex, nofollow">` from `index.html`, and `noindex` from `privacy.html`.
4. Once the site has its address:
   - add `<link rel="canonical" href="https://…/">` and `<meta property="og:url" content="https://…/">` to `index.html`
   - make `og:image` absolute: `https://…/assets/og-image.jpg`
   - add `"url"` and `"image"` to the JSON-LD block
5. Optional: set up a free Web3Forms or Formspree form and add `formEndpoint` (and `formAccessKey` for Web3Forms), so the fault report can also go by email.
6. Test on a real phone:
   - tap Call
   - send a fault report by WhatsApp with a photo
   - send one by text
   - add the service reminder to the calendar
7. Add the site to his Google Business Profile, Facebook page and Golden Pages listing.
8. Rebuild the single-file preview if it's still being sent around: `node tools/build-preview.js`.
