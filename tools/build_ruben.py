import re, json, math, collections, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))
SP = os.path.join(HERE, 'data') + os.sep
SITE = os.path.join(HERE, '..') + os.sep
rows = [r.split('\t') for r in open(SP + 'ruben.tsv', encoding='utf-8').read().split('\n')]
CTRY = {'Suécia': 'Sweden', 'Espanha': 'Spain', 'Alemanha': 'Germany', 'França': 'France', 'Reino Unido': 'UK', 'Itália': 'Italy',
        'Dinamarca': 'Denmark', 'Croácia': 'Croatia', 'Turquia': 'Turkey', 'Chéquia': 'Czechia', 'Hungria': 'Hungary', 'Bulgária': 'Bulgaria',
        'Países Baixos': 'Netherlands', 'Bélgica': 'Belgium', 'Suíça': 'Switzerland', 'Áustria': 'Austria', 'Noruega': 'Norway', 'Grécia': 'Greece'}
SMALL = {'Croatia', 'Turkey', 'Czechia', 'Hungary', 'Bulgaria', 'Netherlands', 'Belgium', 'Switzerland', 'Austria', 'Norway', 'Greece'}


def country(addr, lat, lng):
    for k, v in CTRY.items():
        if k in addr:
            return v
    if (36.8 < lat < 42.2 and -9.6 < lng < -6.15) or lng < -15:
        return 'Portugal'
    return 'Other Europe'


def region(c, lat, lng):
    if c == 'Portugal':
        if lng < -15: return 'Madeira & Azores'
        if lat < 37.45: return 'Algarve'
        if lat >= 41.0 and lng >= -7.95: return 'Trás-os-Montes'
        if lat >= 41.45 or (lat >= 41.35 and lng >= -8.6): return 'Braga & Minho'
        if lat >= 40.75: return 'Porto area'
        if 38.4 <= lat < 39.05 and lng < -8.75: return 'Lisbon area'
        if lat < 39.3: return 'Alentejo'
        return 'Centre'
    if c == 'Spain':
        if 40.2 < lat < 40.65 and -3.95 < lng < -3.45: return 'Madrid'
        if 42.9 < lat < 43.45 and -3.3 < lng < -1.7: return 'Basque Country'
        return 'Spain'
    if c == 'France' and 48.7 < lat < 49.0 and 2.2 < lng < 2.5: return 'Paris'
    if c == 'UK' and 51.3 < lat < 51.7 and -0.5 < lng < 0.3: return 'London'
    return 'Other Europe' if c in SMALL else c


CAT = [(r'Tradicional Portuguesa|^Taberna$|familiar', 'Portuguese'), (r'Petiscaria|Bar com presunto', 'Petiscos & francesinha'),
       (r'Pastelaria|Padaria|Confeitaria|^Café$|Cafetaria|Espresso|Loja de café|brunch|gelados|sobremesas|chás|Frutaria', 'Brunch & sweets'),
       (r'Marisqueira|marisco|peixe', 'Seafood'), (r'Pizaria|Pizzaria', 'Pizza'), (r'Hamburgueria', 'Burgers'),
       (r'japonês|sushi|asiático|chinês|Tailandês|ramen|coreano|vietnam', 'Asian'), (r'italian|Sardenha', 'Italian'), (r'Tapas|espanhol', 'Spanish'),
       (r'^Bar$|Cervejaria|Gastropub|Pub', 'Bars & beer'), (r'Churrasqueira|frango', 'Churrasqueira'),
       (r'Churrascaria|de carne|pratos de carne|Steak|Brasserie', 'Steakhouse'), (r'mexicano', 'Mexican'), (r'brasileiro', 'Brazilian'),
       (r'francês|Provença|Bistro', 'French'), (r'alemão', 'German'), (r'americano', 'American'), (r'Sueco|escandinav', 'Scandinavian'),
       (r'Vegan|vegetariano|Saudável', 'Vegetarian & healthy'), (r'kebab|Comida rápida|sanduíches|Snack', 'Fast food'),
       (r'Mediterrânica', 'Mediterranean'), (r'fusão', 'International'), (r'indiano', 'Indian'), (r'grego', 'Greek')]


def cuisine(c):
    for pat, v in CAT:
        if re.search(pat, c, re.I):
            return v
    return 'Restaurant' if c.startswith('Restaurante') or not c else 'Other'


def price(p):
    m = re.findall(r'\d+', p)
    if p.startswith('€') and not m: return len(p)
    if not m: return 0
    hi = int(m[-1])
    return 1 if hi <= 12 else 2 if hi <= 25 else 3 if hi <= 50 else 4


def area(addr, c):
    parts = [x.strip() for x in addr.split(',')]
    if c != 'Portugal' and len(parts) >= 2: parts = parts[:-1]
    for x in reversed(parts):
        y = re.sub(r'^(PT|de)\s+', '', x)
        y = re.sub(r'\b\d{4}(-\d{3})?\b|\b\d{3}\s?\d{2}\b|\b\d{5}\b', '', y).strip(' ,')
        if y and not re.search(r'\d', y) and len(y) < 40:
            return y
    return ''


GENERIC = {'restaurante', 'restaurant', 'bar', 'the', 'das', 'dos', 'casa', 'braga', 'porto', 'steakhouse', 'café', 'cafe', 'tasca', 'adega',
           'taberna', 'cervejaria', 'pizzaria', 'sushi', 'burger', 'burgers', 'lda', 'lisboa', 'coffee', 'grill', 'house'}
src = open(SITE + 'data.js', encoding='utf-8').read()
ex = [(m.group(1), m.group(2), float(m.group(3)), float(m.group(4))) for m in re.finditer(r'\{id:"([^"]+)",[^\n]*?\bname:"([^"]+)".*?lat:(-?[\d.]+),lng:(-?[\d.]+)', src, re.S)]
# Google place id (gm) of own places: the surest duplicate check, since approx pins can be far off
ex_gm = dict((gm, pid) for pid, gm in re.findall(r'\{id:"([^"]+)"[^\n]*?\bgm:"(\d+)"', src))


def dist(a, b, c, d): return math.hypot((a - c) * 111000, (b - d) * 111000 * math.cos(math.radians(a)))
def toks(s): return {w for w in re.findall(r'[a-zà-ÿ]{3,}', s.lower())} - GENERIC


# Places on Ruben's list that aren't food places, left off the map (Google cid). See PENDING.md.
SKIP = {'9915250311879642712': 'Parque Güell (a park; removed in D-03)'}

out, dups, seen = [], [], set(SKIP)
for n, lat, lng, cat, rat, rev, pr, ph, cid, addr in rows:
    lat, lng = float(lat), float(lng)
    if cid in seen: continue
    seen.add(cid)
    d = [e for e in ex if e[0] == ex_gm.get(cid)] or [e for e in ex if dist(lat, lng, e[2], e[3]) < 250 and toks(n) & toks(e[1])]
    if d:
        dups.append({'name': n, 'id': d[0][0], 'rating': float(rat) if rat else None, 'reviews': int(rev or 0), 'gm': cid})
        continue
    c = country(addr, lat, lng)
    o = {'id': 'rb' + cid, 'name': n, 'src': 'rb', 'cuisine': cuisine(cat), 'gcat': cat, 'price': price(pr),
         'ptxt': pr.replace(' - ', '–') if pr else '', 'city': region(c, lat, lng), 'area': area(addr, c),
         'lat': round(lat, 6), 'lng': round(lng, 6), 'address': addr, 'gm': cid}
    if rat: o['rating'] = float(rat); o['reviews'] = int(rev or 0)
    if ph: o['gp'] = ph
    out.append(o)
open(SITE + 'ruben.js', 'w', encoding='utf-8').write(
    "// Places from Ruben Freitas's shared Google Maps list \"Restaurantes\".\n"
    "// Photo (gp), rating, reviews and price come from Google Maps; gm is the Google Maps place id.\n"
    "window.RUBEN=[\n" + ',\n'.join(json.dumps(o, ensure_ascii=False, separators=(',', ':')) for o in out) + "\n];\n")
json.dump(dups, open(SP + 'dups.json', 'w', encoding='utf-8'), ensure_ascii=False)
sys.stdout.reconfigure(encoding='utf-8')
print(len(out), 'added;', len(dups), 'already on map:', [(x['name'], x['id']) for x in dups])
print(collections.Counter(o['city'] for o in out).most_common())
