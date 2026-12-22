# ZeroLMS hero images: Gemini prompts

Five claymation hero images in the same style as the Send and Sign site, so the two products look like one family.

## How to use these

1. Paste the **shared style block** first, then one scene prompt, into Gemini (image generation). Use the same chat for all five so the characters and lighting stay consistent.
2. Ask for **landscape, 1920 × 907 pixels** (about 2.1 : 1). If Gemini only offers fixed ratios, pick 21:9 or 16:9 and the resize script crops it.
3. Save each image with the file name shown (for example `home.png`) and run:
   `python scripts/resize_hero.py path/to/home.png home`
   This makes the six sizes the site uses (960, 1440 and 1920 wide, in JPG and WebP) in `assets/hero/`.
4. Rebuild the site with `python build.py`.

The text panel sits on the **right** of every hero, so every prompt keeps the right 45% of the picture calm and empty.

---

## Shared style block (paste before every scene)

> Claymation-style 3D illustration, as if handmade from soft matte modelling clay with visible fingerprints and gently rounded edges, lit by warm late-morning sunlight. A bright, friendly Australian office: warm cream walls (#FFFAF0), light timber desk, a potted plant, and large windows showing eucalyptus gum trees and a soft blue sky. Colour palette: soft lavender (#B8A4ED), warm peach (#FFB084), golden ochre (#E8B94A) and deep teal (#1A3A3A) accents on cream. One main clay character with a big, warm smile, simple dot eyes and rosy cheeks, placed in the left half of the frame. Small floating clay icons connected by white dotted paths. Keep the right 45% of the image as uncluttered cream wall with soft light, because website text will sit there. Shallow depth of field, gentle shadows, cheerful and calm. Landscape 1920 × 907. No words, letters, numbers, logos or brand marks anywhere in the image, and no real company products.

---

## 1. Home — `home.png`

> Scene: a smiling clay training manager (woman, short curly hair, lavender cardigan) sits at her desk on the left and waves, next to a laptop whose screen shows simple coloured course tiles and a progress ring. From the laptop, a white dotted path curves up and across the middle of the image carrying three small floating clay icons in order: a round peach play button, a cream quiz card with a big green tick, and a small certificate scroll with a gold ribbon. The path ends at a clay smartphone held by the hand of a happy staff member peeking in at the lower centre. Right side: calm cream wall and window light only.

Alt text: A smiling clay-animated training manager waves from her desk beside a laptop, as a play button, a quiz card with a green tick and a certificate with a ribbon float along a dotted path into a staff member's phone.

## 2. Features — `features.png`

> Scene: a clay HR lead (woman, dark hair in a bun, teal blouse) stands at a standing desk on the left, pointing with one hand at a large clay monitor showing simple progress rings and three coloured course tiles. Around the monitor, four floating clay icons sit on a dotted path: a video screen with a small caption bar underneath, a quiz card with a green tick, a certificate with a gold ribbon, and a calendar page with a little bell. Right side: calm cream wall and window light only.

Alt text: A clay-animated HR lead at her standing desk points to a dashboard of progress rings and course tiles, with floating icons for a captioned video, a quiz with a green tick, a ribboned certificate and a calendar with a bell.

## 3. Pricing — `pricing.png`

> Scene: a relaxed clay office manager (man, beard, peach jumper) sits back in his chair on the left, sipping from a mug of tea, with a laptop open on the desk. A short, cheerful queue of four small, different clay staff members walks along a dotted path from the laptop, each holding a little certificate with a gold ribbon. On the desk sits one oversized clay price tag in ochre with a teal string, left blank, next to a lavender piggy bank that is full and untouched. Right side: calm cream wall and window light only.

Alt text: A relaxed clay-animated office manager sips tea at his desk as a cheerful queue of clay staff members each carry a certificate from his laptop, beside a blank price tag and a full piggy bank.

## 4. Setup guide — `setup.png`

> Scene: a smiling clay IT administrator (young woman, glasses, ochre hoodie) sits at her desk on the left giving a thumbs-up, with a coffee cup beside her. Her laptop screen shows one big rounded "add" button with a plus sign. A dotted path rises from the laptop with four floating clay icons: a small parcel box, a checklist with three green ticks, a round stopwatch, and two little clay people standing together under a shield. Right side: calm cream wall and window light only.

Alt text: A smiling clay-animated IT administrator gives a thumbs-up beside a laptop with a big add button, with floating icons for an app parcel, a ticked checklist, a stopwatch and two people under a shield.

## 5. Book a demo — `contact.png` (square-ish card image)

This one is not a full-width hero. It sits under the text on the Book a demo page, so ask for **1:1 or 4:3** instead and fill the frame (no empty right side).

> Scene: close-up of a laptop on a timber desk. On its screen, a cheerful clay trainer (woman, lavender cardigan, same character as the home image) waves on a video call and holds up a small certificate with a gold ribbon. A steaming mug and a small potted plant sit beside the laptop; gum trees through the window behind. Fill the frame, centred composition.

Alt text: A cheerful clay-animated trainer waves from a laptop screen on a video call, holding up a small certificate with a ribbon.

Run: `python scripts/resize_hero.py path/to/contact.png contact --card`

---

## Checks before you use an image

- No text, letters or logos crept in (Gemini sometimes adds fake writing on screens: regenerate or ask it to remove it).
- Right 45% is calm enough for the text panel (not needed for `contact`).
- Hands and faces look right, and the characters match across images.
- If you change what a scene shows, update the matching `alt` text in `src/pages/*.html`.
