import json, base64, re, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))
SP = os.path.join(HERE, 'data') + os.sep
P = os.path.join(HERE, '..', 'ruben.js')
D = json.loads(base64.b64decode(open(SP + 'desc.b64').read()).decode('utf-8'))

NOUN = {"Restaurant": "Restaurant", "Portuguese": "Portuguese restaurant", "Brunch & sweets": "Café and sweets spot",
        "Bars & beer": "Bar", "Pizza": "Pizzeria", "Seafood": "Seafood restaurant", "Burgers": "Burger place",
        "Fast food": "Fast-food spot", "Churrasqueira": "Churrasqueira (grill house)", "Steakhouse": "Steakhouse",
        "Other": "Place"}
NAT = {"portuguese", "italian", "spanish", "french", "japanese", "chinese", "korean", "mexican", "brazilian", "indian",
       "thai", "american", "german", "swedish", "danish", "asian", "mediterranean", "minho", "porto", "braga", "lisbon",
       "douro", "peso", "régua"}

NEG=re.compile(r'\b(arrogant|rude|unfriendly|impolite|dirty|slow|wait(ing)?|queue|overpriced|expensive|price|prices|bill|cold|noisy|noise|bad|worst|disappoint\w*|problem|mistake|complain\w*|smell|tourist trap|small portions?|reservation|card|cash|parking|toilet|bathroom)\b',re.I)
def tidy(t):
    w = t.strip().lower().split()
    return ' '.join(x.capitalize() if x in NAT else x for x in w)

def join(xs):
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]

def trim(t, n=280):
    t = re.sub(r'\s*\n\s*\n\s*', '\n', t.strip())
    if len(t) <= n: return t
    cut = t[:n]
    k = max(cut.rfind('. '), cut.rfind('! '))
    return (cut[:k + 1] if k > n * 0.5 else cut[:cut.rfind(' ')].rstrip(',;:') + '…')

lines = open(P, encoding='utf-8').read().split('\n')
out, n_tp, n_own, n_gs = [], 0, 0, 0
for ln in lines:
    s = ln.strip()
    if s.startswith('{') and '"src":"rb"' in s.replace(' ', ''):
        body = s.rstrip(',')
        r = json.loads(body)
        d = D.get(str(r['gm'])) or {}
        tp = []
        for name, c in d.get('tp') or []:
            t = tidy(name)
            if t and t not in ("food","place","restaurant","staff","service","menu") and not NEG.search(t) and t not in tp and t.lower() != r['name'].lower(): tp.append(t)
        noun = NOUN.get(r['cuisine'], r['cuisine'] + ' restaurant')
        where = r.get('area') or r.get('city')
        desc = f"{noun} in {where}."
        if tp:
            desc += f" Reviewers talk most about {join(tp[:3])}."
            n_tp += 1
        r['desc'] = desc
        if len(tp) > 3: r['tp'] = tp[3:9]
        else: r.pop('tp', None)
        if d.get('ed'):
            r['gsum'] = d['ed'][0]; n_gs += 1
        if d.get('own'):
            r['own'] = trim(d['own']); n_own += 1
        out.append(json.dumps(r, ensure_ascii=False, separators=(',', ':')) + (',' if s.endswith(',') else ''))
    else:
        out.append(ln)
open(P, 'w', encoding='utf-8').write('\n'.join(out))
print('fetched', len(D), 'with topics', n_tp, 'google summary', n_gs, 'own text', n_own)
