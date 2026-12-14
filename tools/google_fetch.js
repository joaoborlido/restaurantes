// Snippets run in the built-in browser on a google.com/maps tab (signed out, cookies rejected).
// They use Google Maps' own internal endpoints, so they can break if Google changes them.
// Go slowly (1-2 s between requests). If Google shows an "unusual traffic" captcha, STOP:
// do not try to solve it; wait or ask the user.
// Results are kept in localStorage on google.com so a page reload doesn't lose them.

// 1. LIST: open the shared list link, then find the request in performance entries:
//    /maps/preview/entitylist/getlist?...!4i500...   (max 500 items per page)
//    JSON (after the first line) -> j[0][8] = items. Per item x:
//      x[2] name, x[1][4] address, x[1][5][2]/[3] lat/lng, x[1][6] = [a, b] signed int64 ids
//    Next page: token at J(resp)[1]; make it websafe base64 (+ -> -, / -> _, strip =)
//    and insert `!5B<token>` right after `!4i500` in the same URL.
//    Saved as localStorage.__all603 = [{name, addr, lat, lng, cid:[a, b]}].

// 2. PLACE DETAILS: click any place once and save its /maps/preview/place?... URL as
//    localStorage.__PT (the template). Then for each place:
const hx = s => '0x' + BigInt.asUintN(64, BigInt(s)).toString(16);
function placeUrl(T, x) {
  const n = encodeURIComponent(x.name.replace(/!/g, ''));   // "!" breaks the pb string
  return T.replace('hl=pt-PT', 'hl=en')
    .replace(/!1s0x[0-9a-f]+%3A0x[0-9a-f]+/, '!1s' + hx(x.cid[0]) + '%3A' + hx(x.cid[1]))
    .replace(/!4m2!3d[-\d.]+!4d[-\d.]+/, `!4m2!3d${x.lat}!4d${x.lng}`)
    .replace(/!39s[^&]*/, '!39s' + n.replace(/%20/g, '+'))
    .replace(/&q=.*/, '&q=' + n);
}
async function place(x) {
  const t = await (await fetch(placeUrl(localStorage.__PT, x))).text();
  return JSON.parse(t.slice(t.indexOf('\n') + 1))[6] || [];
}
// Fields in p = place(x):
//   p[11] name, p[13] categories, p[39] address, p[4][7] rating, p[4][8] review count
//   p[37][0][1][6][0] photo URL (lh3.googleusercontent.com/grass-cs/...; we store the path as `gp`)
//     the first image can be a Street View thumbnail (streetviewpixels-pa...): take the first lh3 .../grass-cs/ URL instead.
//   p[175] per-person price strings like "15 - 20 €"
//     (Dec 14 2026: no longer in this response, even for places that show a price; p[175][9] only holds the
//      price options of Google's review form, not the place's price.)
//   p[32] Google's editorial summary (rare): [[_, short], [_, long]]
//   p[153][0] review topics: a[1] = topic text, a[3][4] = number of reviews mentioning it
//   p[154][0][0] the business's own description (any language)
//   Google Maps link for a place: https://www.google.com/maps?cid=<unsigned b>

// 3. GETTING DATA OUT of the google.com tab (it can't POST to localhost, and long text
//    returned through the JS tool gets mangled): base64 it into the URL hash of the local site,
//    then POST it from there to tools/recv.py (port 8765), which writes into tools/data/.
//    On google.com:   location.href = 'http://localhost:8811/#D=' + btoa(unescape(encodeURIComponent(JSON.stringify(obj))))
//    On localhost:    fetch('http://127.0.0.1:8765/desc.b64', {method: 'POST', body: location.hash.slice(3)})

// 4. HOURS (D-06): p[203][0] = this week's opening hours, 7 days:
//      day = [name, 1..7 (Mon..Sun), [y,m,d], [[text, [[h, m?], [h, m?]]], ...], ...]
//      "Closed" has no times; an empty end [] means midnight. Holiday weeks can differ.
//    Places: Ruben's from localStorage.__all603 (id = 'rb' + unsigned cid[1]); own places from
//    localStorage.__own ({id: {name, lat, lng, gm}}): cid ['0', gm] works, only the second half is needed.
//    Each day is stored as "HHMM-HHMM,HHMM-HHMM" ("" closed, "0000-2400" 24 hours), saved in
//    localStorage.__hrs = {id: [Mon..Sun] | null}. ~670 places at 1.1-1.6 s each: keep the tab in
//    front, or Chrome slows its timers to one request every few seconds.
//    Export it as hours.b64 (step 3), then run `python tools/build_hours.py` to write hours.js.
