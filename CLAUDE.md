# Restaurantes map

A static, single-page restaurant map (Leaflet + markercluster from cdnjs, Esri light-gray tiles).
Live: https://joaoborlido.github.io/restaurantes/ (GitHub Pages from `main`, repo root, `.nojekyll`).

## Files
- `index.html`: all UI, CSS and JS (filters, list, pins, detail card, phone bottom-sheet layout ≤760px).
- `data.js`: `window.RESTAURANTS`, the user's own 74 places from TikTok and Instagram (hand-curated: vibe, dishes, note).
- `ruben.js`: `window.RUBEN`, 594 places from Ruben Freitas's shared Google Maps list. **Generated**: don't hand-edit; rebuild with `tools/` (see NOTES.md).
- `img/` (TikTok frames), `img/food/` (Instagram and Basque photos). Ruben's photos are linked from Google, not stored.
- `NOTES.md`: how the data was fetched and known gaps. Read it before data work.
- `PENDING.md`: the backlog. Work lines, tickets (`F-01`…), status and branch names. Read it when the user asks what's next or for a new feature.

## Working on it
- Preview: Browser pane `preview_start` name `map` (python http.server on 127.0.0.1:8811).
- After changing `data.js`, `ruben.js` or `hours.js`, bump `?v=N` on their `<script>` tags in `index.html` so phones reload them.
- Test at a PC size (1366×768) and phone size (375×812) and check the console before publishing.
- Work each ticket on its own branch `<line>/<ID>-<short-name>` (see PENDING.md); merge into `main` to publish. Update the ticket status when starting and finishing.
- Publish: `git -c user.name="joaoborlido" -c user.email="joaoborlido@users.noreply.github.com" commit` on `main`, then `git push`.
  Pages deploys take 2–10 min and sometimes time out on GitHub's side; push an empty commit to retry.
  Confirm with `curl` on the live URL.

## Rules
- Link Google photos (`lh3.googleusercontent.com/<gp>=w..-h..-p-k-no`), never copy them into the repo.
- Don't put quoted review text on the site; descriptions are built from review topics.
- If Google Maps shows an "unusual traffic" captcha, stop querying; never solve it.
- The repo is public: no personal details in files or commits.
- The user writes casually with typos, in English; reply in plain, short English.
