# Pending work

The plan for what to build next, grouped into **lines** (main areas of work). Each line has **tickets**.

## How this works
- **Ticket ID** = line letter + number, e.g. `F-03`. IDs are never reused.
- **Status**: `idea` (not decided) → `planned` (the user wants it) → `doing` → `done`.
- **Branch**: each ticket is built on its own branch, named `<line>/<ID>-<short-name>`, e.g. `feature/F-01-near-me`.
  When it works and is tested, merge it into `main` (which publishes the site) and delete the branch.
  Tiny fixes can go straight to `main`.
- **When starting a ticket**: set it to `doing`. **When finishing**: set it to `done`, add the date, and move it to "Done" at the bottom.
- **New wishes from the user** get a new ticket in the right line, status `planned`.

## Lines
| Line | Letter | Branch prefix | What it covers |
|---|---|---|---|
| Features | F | `feature/` | New things you can do on the map |
| Data | D | `data/` | Places, ratings, photos, descriptions |
| Design | S | `design/` | Look and layout, PC and phone |
| Maintenance | M | `fix/` | Bugs, speed, keeping the site working |

---

## F: Features
| ID | Title | Status | Notes |
|---|---|---|---|
| F-08 | Back up Want to go / Been there and notes | planned | Export / Import buttons (a small file or a copyable code). No login, nothing stored in the repo |
| F-09 | My own notes on a place | doing | Short private note on the card, saved on the device like the marks. Icon in the list, searchable, "With a note" chip |

## D: Data
| ID | Title | Status | Notes |
|---|---|---|---|
| D-09 | Refresh opening hours | planned | Refetch `hours.js` in mid-January (the Dec fetch may have holiday hours). (The card already shows the date the hours were checked.) |
| D-10 | Places with no price | planned | 108 of Ruben's places have no price on Google, so the Price filter hides them. Options: a "Price unknown" chip, or a guess from cuisine. Ask the user which before changing data |

## S: Design
| ID | Title | Status | Notes |
|---|---|---|---|
| | | | No tickets yet. |

## M: Maintenance
| ID | Title | Status | Notes |
|---|---|---|---|
| M-01 | Fix counts in the notes | planned | NOTES.md says 602 of Ruben's places show (`ruben.js` has 592); D-06 says 634 of 671 have hours (the map has 665). Recount and update NOTES.md and CLAUDE.md |

---

## Done
| ID | Title | Done on |
|---|---|---|
| (before tickets) | Ruben's list, Google ratings, source filter, multi-select filters, scrolling filters on PC, rating filter, descriptions | 2026-12-14 |
| F-01 | "Near me": button finds you, shows a blue dot, sorts by distance and shows km on each place | 2026-12-14 |
| F-02 | Sort the list: by region, top rated, most reviews, nearest | 2026-12-14 |
| S-01 | Phone list is squeezed: filters now fold behind a "Filters" button on phone (shows how many are on) | 2026-12-14 |
| F-03 | Want to go / Been there: buttons on the place card, ♥/✓ in the list, filter chips (want, been, not been yet). Saved on the device only | 2026-12-14 |
| F-05 | Surprise me: button on the map opens a random place from the current filters | 2026-12-14 |
| F-04 | Share a place: Share button on the card (phone share menu, or copies the link on PC); `#p=<id>` links open that card | 2026-12-14 |
| D-06 | Opening hours: 634 of 671 places, in `hours.js` (built by `tools/build_hours.py`) | 2026-12-14 |
| F-06 | Open now: filter chip, Open/Closed in the list, today's status and the week's hours on the card (in each place's own time zone) | 2026-12-14 |
| D-02 | Duplicates: Shoyu Noodle Bar, Três Pipos and Los Pepes showed twice; now one entry each (exact pin, "Also on Ruben's list"). Dedupe matches Google ids first | 2026-12-14 |
| D-04 | Missing photos and ratings: filled Semente and Aqui às 5 from Google. The 108 missing prices aren't on Google; Ericks Pankakor is gone from Google; Torrão is D-07 | 2026-12-14 |
| D-07 | Restaurante Torrão: now the Valdigem listing (pin, photo, ★ 4.3, hours, description) | 2026-12-14 |
| D-03 | Parque Güell removed (it's a park); kept out of rebuilds by `SKIP` in `tools/build_ruben.py` | 2026-12-14 |
| D-01 | Ratings for own places: Gema, Complexo (temporarily closed), Cortesia (also on Ruben's list, was shown twice), Marché aux Puces, The Bus Café. Solya and Bread n' Beef aren't on Google; Bap Mokja is D-08 | 2026-12-14 |
| D-08 | Bap Mokja removed (Google lists it as permanently closed) | 2026-12-14 |
| F-07 | Search: ignores accents and word order, name matches first, Enter opens the top match, × to clear, says when filters hide matches | 2026-12-14 |
