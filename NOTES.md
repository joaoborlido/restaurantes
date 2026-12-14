# Notes: data, gaps and ideas

Read when working on the data or picking the next feature. Update at the end of a session.
Last updated: 2026-12-14.

## Where the places come from
| Source | File | Count | Badge |
|---|---|---|---|
| User's TikTok "restaurantes" folder | `data.js` (has `tiktok`) | 59 | TikTok |
| User's Instagram saved posts | `data.js` (has `ig`) | 15 | Instagram |
| Ruben Freitas's Google Maps list "Restaurantes" (603 places) | `ruben.js` (`src:"rb"`) | 597 | red map pin |

6 of Ruben's places were already on the map; they stay in `data.js` with `alsoRb:true` and show "Also on Ruben's list":
António, Tasca do Paiol, Porinhos, O Velho Eurico, Sara Melissa, Garden Braga Café.

## Fields
- `data.js`: id, name, ayce, cuisine, price (1–4), city (= region), area, lat, lng, approx, address, vibe, dishes[], tiktok | ig, img, note,
  plus from Google: rating, reviews, gm (place cid), alsoRb.
- `ruben.js`: id (`rb<cid>`), name, src, cuisine (English group), gcat (Google category, Portuguese), price (0 = not listed), ptxt ("15–20 €"),
  city (region), area, lat, lng, address, gm, rating, reviews, gp (photo path), desc (built sentence), tp[] (extra review topics),
  gsum (Google summary, rare), own (the restaurant's own text, trimmed, any language).
- Regions (`ORDER` in index.html): Portugal regions, then countries. Region rules are in `tools/build_ruben.py`.

## Rebuilding Ruben's data (tools/)
Raw inputs live in `tools/data/`, which is git-ignored (Google data, local only).
1. Fetch with the browser snippets in `tools/google_fetch.js` → `tools/data/ruben.tsv` and `tools/data/desc.b64`
   (use `python tools/recv.py tools/data` to receive them).
2. `python tools/build_ruben.py`: writes `ruben.js` from `ruben.tsv` (regions, cuisines, prices, dedupe against `data.js`).
3. `python tools/add_desc.py`: adds desc, tp, gsum and own from `desc.b64`. **Run it after step 2 every time**, since step 2 rewrites `ruben.js`.
4. Bump `?v=` on the script tags.
Ratings for the user's own places were looked up by opening `google.com/maps/search/<name + address>/@lat,lng` one at a time
and reading the place panel; results were checked by distance (matches over ~3 km were dropped).

## Known gaps
- Own places without a Google rating: Solya, Gema, Complexo Steak House, Bap Mokja, Bread n' Beef, The Bus Café,
  Marché aux Puces de Saint-Ouen (a flea market), Cortesia (Google's match was 10 km away, dropped).
- Shoyu Noodle Bar is both in `data.js` and Ruben's list (dedupe missed it), so it shows twice.
- Parque Güell is on Ruben's list but is a park.
- Ruben's list: 4 places without a photo, 5 without a rating, ~108 without a price.
- Google's internal endpoints can change; `google_fetch.js` documents the field positions as of Dec 2026.

## Ideas not built yet (suggested to the user, none chosen yet)
1. "Near me": locate the user and sort the list by distance.
2. Sort options: rating, review count, distance.
3. "Want to go" / "Been there" marks saved in localStorage, with filters.
4. Share button: a link that opens a place's card (e.g. `#p=<id>`).
5. "Surprise me": random place from the current filters.
6. "Open now": would need opening hours fetched from Google (slow, like the descriptions).
7. Refresh Ruben's list later and fetch only new places.

## History (short)
- Built from the TikTok folder, then phone layout, food photos, all-you-can-eat filter, Instagram places, GitHub Pages.
- Dec 13–14 2026: Ruben's list, Google ratings, source filter, multi-select filters, scrolling filter box on PC,
  rating filter, descriptions from review topics.
