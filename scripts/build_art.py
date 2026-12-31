import re
"""Draws the animated README artwork using live coding stats.

Run from the repository root: python scripts/build_art.py
Stats come from the portfolio API. If a platform is unreachable, its last good values are kept.
"""
import base64, datetime, json, math, os, random, urllib.request

API = 'https://harivansh-b.vercel.app/api/profiles?id='
CACHE = 'scripts/stats.json'
os.makedirs('assets', exist_ok=True)
stats = json.load(open(CACHE, encoding='utf-8')) if os.path.exists(CACHE) else {}
TODAY = datetime.datetime.now(datetime.timezone.utc).date()
SINCE = (TODAY - datetime.timedelta(days=371)).isoformat()
for _id in ('leetcode', 'codeforces', 'codechef', 'atcoder', 'github'):
    try:
        with urllib.request.urlopen(urllib.request.Request(API + _id, headers={'User-Agent': 'readme-art'}), timeout=25) as r:
            d = json.load(r)
        new = {'value': d['value'], 'label': d['label'], 'stats': d['stats'], 'history': [h[1] for h in d.get('history', [])],
               'split': d.get('split', {}).get('parts', []), 'days': {k: v for k, v in sorted(d['days'].items()) if k >= SINCE} if _id in ('leetcode', 'github') else {}}
        if int(new['value'].replace(',', '')) > 0 and (_id == 'github' or len(new['history']) > 1):
            stats[_id] = new
    except Exception as e:
        print('kept previous values for', _id, '-', e)
json.dump(stats, open(CACHE, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)

def stat(_id, label):
    return next(x['value'] for x in stats[_id]['stats'] if x['label'] == label)
def tier(_id):
    return stats[_id]['label'].split('\u00b7')[-1].strip()

MONO = "font-family=\"'JetBrains Mono','SFMono-Regular',Consolas,monospace\""
SANS = "font-family=\"'Segoe UI',Inter,Helvetica,Arial,sans-serif\""
CALM = '@media(prefers-reduced-motion:reduce){*{animation:none!important}}'
BLUE, CYAN, PURPLE, GREEN, ORANGE, RED, YELLOW, INK, DIM = '#7aa2f7', '#7dcfff', '#bb9af7', '#9ece6a', '#ff9e64', '#f7768e', '#e0af68', '#c0caf5', '#a9b1d6'
random.seed(11)

def save(name, body):
    open(f'assets/{name}.svg', 'w', encoding='utf-8', newline='\n').write(body)

def text(x, y, s, size, fill=INK, font=SANS, anchor='start', weight=400, extra=''):
    return f'<text x="{x}" y="{y}" {font} font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'

def packet(path, dur, begin, color, r=6, times='0;.1;.9;1', points='0;1'):
    return (f'<circle r="{r}" fill="{color}" opacity="0"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" keyPoints="{points}" keyTimes="0;1" calcMode="linear" path="{path}"/>'
            f'<animate attributeName="opacity" dur="{dur}s" begin="{begin}s" repeatCount="indefinite" keyTimes="{times}" values="0;1;1;0"/></circle>')

def stars(n, w, h, cls):
    one = ''.join(f'<circle cx="{random.randint(0, w)}" cy="{random.randint(0, h)}" r="{random.choice([.7, 1, 1.4, 2])}" fill="{random.choice([INK, CYAN, PURPLE, "#fff"])}" opacity="{random.choice([.4, .7, 1])}"/>' for _ in range(n))
    return f'<g class="{cls}">{one}<g transform="translate({w})">{one}</g></g>'

_n = 0
def roll(x, y, s, size, fill, delay=0):
    """Digits spin a full turn and land on the same value, so the number shown is always right."""
    global _n
    out, w, h = [], size * .58, size * 1.25
    cx = x
    for i, ch in enumerate(s):
        if not ch.isdigit():
            k = 1 if ch.isalpha() else .5
            out.append(text(round(cx + w * k / 2, 1), y, ch, size, fill, SANS, 'middle', 700)); cx += w * k; continue
        _n += 1
        d = int(ch)
        col = ''.join(text(cx + w / 2, round(y + k * h, 1), (d + k) % 10, size, fill, SANS, 'middle', 700) for k in range(11))
        out.append(f'<clipPath id="r{_n}"><rect x="{cx:.1f}" y="{y-size*.95:.1f}" width="{w:.1f}" height="{h*.97:.1f}"/></clipPath><g clip-path="url(#r{_n})"><g>{col}'
                   f'<animateTransform attributeName="transform" type="translate" dur="9s" begin="{delay+i*.12:.2f}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.22;1" keySplines=".2 .7 .1 1;0 0 1 1" values="0 0;0 {-10*h:.1f};0 {-10*h:.1f}"/></g></g>')
        cx += w
    return ''.join(out)

# ================================================================ header: glass profile over a moving aurora
AURORA = f"""<radialGradient id="a1"><stop stop-color="{BLUE}" stop-opacity=".75"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
<radialGradient id="a2"><stop stop-color="{PURPLE}" stop-opacity=".7"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>
<radialGradient id="a3"><stop stop-color="#2ac3de" stop-opacity=".6"/><stop offset="1" stop-color="#2ac3de" stop-opacity="0"/></radialGradient>
<radialGradient id="a4"><stop stop-color="{RED}" stop-opacity=".42"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>"""
DRIFT = """.m1{animation:m1 13s ease-in-out infinite alternate}.m2{animation:m2 17s ease-in-out infinite alternate}.m3{animation:m3 15s ease-in-out infinite alternate}.m4{animation:m1 19s ease-in-out infinite alternate-reverse}
@keyframes m1{from{transform:translate(-120px,-40px) scale(1)}to{transform:translate(220px,60px) scale(1.25)}}@keyframes m2{from{transform:translate(160px,50px) scale(1.2)}to{transform:translate(-220px,-50px) scale(.95)}}@keyframes m3{from{transform:translate(0,60px) scale(.9)}to{transform:translate(-160px,-70px) scale(1.3)}}"""

def header():
    avatar = base64.b64encode(open('scripts/avatar.jpg', 'rb').read()).decode()
    dots = ''
    for col in range(30):
        g = ''.join(f'<circle cx="{620+col*20}" cy="{14+row*20}" r="{max(.6, 5.6*(col/29)*(1-row/17)):.1f}"/>' for row in range(16))
        dots += f'<g class="ht" style="animation-delay:-{(30-col)*.13:.2f}s">{g}</g>'
    name = 'Harivansh B'
    roles = ['Backend engineering', 'Distributed systems', 'AI products', 'Competitive programming']
    n, rot = len(roles), ''
    for i, t in enumerate(roles):
        a, b = i / n, (i + 1) / n
        ks = f'0;{a+.001:.3f};{a+.04:.3f};{b-.03:.3f};{b-.001:.3f};1'
        rot += f'<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" keyTimes="{ks}" values="0;0;1;1;0;0"/><animateTransform attributeName="transform" type="translate" dur="12s" repeatCount="indefinite" keyTimes="{ks}" values="0 24;0 24;0 0;0 0;0 -24;0 -24"/>{text(64, 262, t, 42, CYAN, SANS, "start", 600)}</g>'
    hud = ''
    for i, (v, lab, c) in enumerate([(stats['leetcode']['value'], 'LeetCode rating', ORANGE), ('3x', 'ICPC Regionalist', CYAN), (stats['codeforces']['value'], 'Codeforces rating', GREEN), ('9.205', 'CGPA out of 10', PURPLE)]):
        x = 60 + i * 214
        hud += f'<rect x="{x}" y="372" width="198" height="92" rx="16" fill="#fff" fill-opacity=".07" stroke="{c}" stroke-opacity=".45" stroke-width="1.5"/>' + roll(x + 18, 418, v, 40, '#fff', i * .3) + text(x + 19, 448, lab, 19, INK)
    save('banner', f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1200 500" role="img" aria-label="Harivansh B, software engineer in backend, distributed systems and AI. LeetCode rating {stats['leetcode']['value']}, 3 times ICPC regionalist, Codeforces rating {stats['codeforces']['value']}, CGPA 9.205 out of 10">
<defs>{AURORA}
<linearGradient id="nm" gradientUnits="userSpaceOnUse" x1="60" x2="780" y1="0" y2="0"><stop stop-color="#fff"/><stop offset=".4" stop-color="#fff"/><stop offset=".5" stop-color="{CYAN}"/><stop offset=".6" stop-color="{PURPLE}"/><stop offset=".72" stop-color="#fff"/><stop offset="1" stop-color="#fff"/><animateTransform attributeName="gradientTransform" type="translate" values="-560 0;560 0;560 0" keyTimes="0;.6;1" dur="6s" repeatCount="indefinite"/></linearGradient>
<radialGradient id="hb"><stop stop-color="{CYAN}" stop-opacity=".75"/><stop offset=".45" stop-color="{PURPLE}" stop-opacity=".42"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient><filter id="gw" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="16"/></filter><filter id="rb" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="11"/></filter>
<linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{CYAN}"/><stop offset=".5" stop-color="{PURPLE}"/><stop offset="1" stop-color="{RED}"/></linearGradient>
<linearGradient id="bd" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="600" y2="0" spreadMethod="reflect"><stop stop-color="#3b4261"/><stop offset=".5" stop-color="{CYAN}"/><stop offset="1" stop-color="{PURPLE}"/><animateTransform attributeName="gradientTransform" type="translate" values="0 0;1200 0" dur="7s" repeatCount="indefinite"/></linearGradient>
<clipPath id="c"><rect width="1200" height="500" rx="26"/></clipPath><clipPath id="av"><circle cx="985" cy="196" r="112"/></clipPath></defs>
<style>{DRIFT}.ht{{animation:ht 3.9s ease-in-out infinite}}@keyframes ht{{0%,100%{{opacity:.1}}50%{{opacity:.55}}}}.ri{{transform-box:fill-box;transform-origin:center;animation:ri 8s linear infinite}}@keyframes ri{{to{{transform:rotate(360deg)}}}}.rv{{animation-direction:reverse;animation-duration:14s}}.wv{{transform-box:fill-box;transform-origin:center;animation:wv 4.8s ease-out infinite}}@keyframes wv{{from{{transform:scale(1);opacity:.55}}to{{transform:scale(1.7);opacity:0}}}}.fl{{animation:fl 5s ease-in-out infinite}}@keyframes fl{{50%{{transform:translateY(-10px)}}}}.gl{{animation:gl 4s ease-in-out infinite}}@keyframes gl{{0%,100%{{opacity:.5}}50%{{opacity:1}}}}{CALM}</style>
<g clip-path="url(#c)"><rect width="1200" height="500" fill="#12131d"/>
<ellipse class="m1" cx="200" cy="80" rx="460" ry="260" fill="url(#a1)"/><ellipse class="m2" cx="900" cy="140" rx="480" ry="280" fill="url(#a2)"/><ellipse class="m3" cx="620" cy="480" rx="520" ry="240" fill="url(#a3)"/><ellipse class="m4" cx="1080" cy="480" rx="380" ry="230" fill="url(#a4)"/>
<rect width="1200" height="500" fill="#12131d" fill-opacity=".28"/><g fill="#fff">{dots}</g>
<circle class="gl" cx="985" cy="196" r="250" fill="url(#hb)"/><circle class="gl" cx="985" cy="196" r="126" fill="none" stroke="url(#rg)" stroke-width="20" filter="url(#rb)"/><g fill="none" stroke="url(#rg)"><circle class="wv" cx="985" cy="196" r="124" stroke-width="2"/><circle class="wv" style="animation-delay:-1.6s" cx="985" cy="196" r="124" stroke-width="2"/><circle class="wv" style="animation-delay:-3.2s" cx="985" cy="196" r="124" stroke-width="2"/>
<circle class="ri" cx="985" cy="196" r="126" stroke-width="8" stroke-dasharray="520 272" stroke-linecap="round"/><circle class="ri rv" cx="985" cy="196" r="144" stroke-width="3" stroke-dasharray="120 60 30 91.6" stroke-linecap="round"/></g>
<image xlink:href="data:image/jpeg;base64,{avatar}" href="data:image/jpeg;base64,{avatar}" x="873" y="84" width="224" height="224" clip-path="url(#av)"/>
{text(64, 90, 'Software Engineer', 28, INK, SANS, 'start', 600)}<g class="gl" filter="url(#gw)">{text(56, 200, name, 122, BLUE, SANS, 'start', 800)}</g>{text(56, 200, name, 122, 'url(#nm)', SANS, 'start', 800)}{rot}{text(64, 322, 'B.E. Computer Science, SSN College of Engineering, 2027', 25, DIM)}
{hud}</g><rect x="1.5" y="1.5" width="1197" height="497" rx="26" fill="none" stroke="url(#bd)" stroke-width="3"/></svg>""")

# ================================================================ project scenes
CSS = f'''.dash{{stroke-dasharray:5 11;animation:da 1.1s linear infinite}}.pu{{transform-box:fill-box;transform-origin:center;animation:pu 2.6s ease-out infinite}}.bo{{transform-box:fill-box;transform-origin:center;animation:bo 3s ease-in-out infinite}}
.dw{{stroke-dasharray:1;animation:dw 8s ease-in-out infinite}}.sh{{animation:sh 8s ease-in-out infinite}}.gr{{transform-box:fill-box;transform-origin:bottom;animation:gr 7s cubic-bezier(.2,.8,.2,1) infinite}}
@keyframes da{{to{{stroke-dashoffset:-16}}}}@keyframes pu{{from{{transform:scale(1);opacity:.8}}to{{transform:scale(2);opacity:0}}}}@keyframes bo{{50%{{transform:scale(1.06)}}}}
@keyframes dw{{0%{{stroke-dashoffset:1}}35%,94%{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:0}}}}@keyframes sh{{0%,8%{{opacity:0}}18%,94%{{opacity:1}}100%{{opacity:0}}}}@keyframes gr{{0%,10%{{transform:scaleY(0)}}40%,95%{{transform:scaleY(1)}}100%{{transform:scaleY(0)}}}}'''

def halftone(x0, cols, rows, size=20):
    out = ''
    for col in range(cols):
        g = ''.join(f'<circle cx="{x0+col*size}" cy="{12+row*size}" r="{max(.6, 5.4*(col/(cols-1))*(1-row/(rows+1))):.1f}"/>' for row in range(rows))
        out += f'<g class="ht" style="animation-delay:-{(cols-col)*.13:.2f}s">{g}</g>'
    return f'<g fill="#fff">{out}</g>'
HT = '.ht{animation:ht 3.9s ease-in-out infinite}@keyframes ht{0%,100%{opacity:.07}50%{opacity:.34}}'

def panel(slug, w, h, label, body, css='', tint=(BLUE, PURPLE)):
    """Glass panel shared by the data sections."""
    save(slug, f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><defs><radialGradient id="p1"><stop stop-color="{tint[0]}" stop-opacity=".5"/><stop offset="1" stop-color="{tint[0]}" stop-opacity="0"/></radialGradient><radialGradient id="p2"><stop stop-color="{tint[1]}" stop-opacity=".48"/><stop offset="1" stop-color="{tint[1]}" stop-opacity="0"/></radialGradient>
<linearGradient id="bd" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="600" y2="0" spreadMethod="reflect"><stop stop-color="#3b4261"/><stop offset=".5" stop-color="{tint[0]}"/><stop offset="1" stop-color="{tint[1]}"/><animateTransform attributeName="gradientTransform" type="translate" values="0 0;1200 0" dur="7s" repeatCount="indefinite"/></linearGradient><clipPath id="c"><rect width="{w}" height="{h}" rx="26"/></clipPath></defs>
<style>{DRIFT}{HT}{css}{CALM}</style><g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="#12131d"/><ellipse class="m1" cx="180" cy="40" rx="480" ry="{h*.6:.0f}" fill="url(#p1)"/><ellipse class="m2" cx="980" cy="{h}" rx="520" ry="{h*.65:.0f}" fill="url(#p2)"/><rect width="{w}" height="{h}" fill="#12131d" fill-opacity=".5"/>{halftone(w-440, 22, 9)}{body}</g><rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="26" fill="none" stroke="url(#bd)" stroke-width="3"/></svg>''')

def leetcode():
    L = stats['leetcode']
    parts = [(x['label'], x['value'], c) for x, c in zip(L['split'], ('#73daca', YELLOW, RED))]
    total, R = sum(v for _, v, _ in parts), 104
    C, body, off = 2 * math.pi * R, f'<circle cx="190" cy="206" r="104" fill="none" stroke="#fff" stroke-opacity=".08" stroke-width="22"/>', 0
    for i, (lab, v, c) in enumerate(parts):
        ln = C * v / total - 6
        body += f'<circle cx="190" cy="206" r="{R}" fill="none" stroke="{c}" stroke-width="22" stroke-linecap="butt" transform="rotate({-90+360*off/total:.2f} 190 206)" stroke-dasharray="{ln:.1f} {C:.1f}"><animate attributeName="stroke-dasharray" dur="9s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.22;1" keySplines=".2 .8 .2 1;0 0 1 1" values="0 {C:.1f};{ln:.1f} {C:.1f};{ln:.1f} {C:.1f}"/></circle>'
        off += v
        y = 124 + i * 72
        w = 360 * v / total
        body += text(350, y, lab, 24, c, SANS, 'start', 700) + text(710, y, f'{v:,}', 24, '#fff', SANS, 'end', 700) + f'<rect x="350" y="{y+14}" width="360" height="12" rx="6" fill="#fff" fill-opacity=".09"/><rect x="350" y="{y+14}" height="12" rx="6" fill="{c}" width="{w:.0f}"><animate attributeName="width" dur="9s" begin="{i*.15}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.2;1" keySplines=".2 .8 .2 1;0 0 1 1" values="0;{w:.0f};{w:.0f}"/></rect>'
    body += text(190, 214, stat('leetcode', 'Problems solved'), 46, '#fff', SANS, 'middle', 800) + text(190, 244, 'solved', 22, DIM, SANS, 'middle') + text(56, 60, 'LeetCode', 28, ORANGE, SANS, 'start', 700)
    body += '<path d="M764 92 V322" stroke="#fff" stroke-opacity=".14" stroke-width="2"/>' + text(806, 116, 'Contest rating', 22, DIM) + roll(802, 190, L['value'], 72, '#fff') + text(806, 230, f"{tier('leetcode')}, {stat('leetcode', 'Contest standing').lower()}", 25, ORANGE, SANS, 'start', 700)
    body += text(806, 288, stat('leetcode', 'Contests'), 32, '#fff', SANS, 'start', 700) + text(806, 316, 'contests', 20, DIM) + text(940, 288, stat('leetcode', 'Longest streak'), 32, '#fff', SANS, 'start', 700) + text(940, 316, 'longest streak', 20, DIM)
    start = TODAY - datetime.timedelta(days=TODAY.weekday() + 7 * 51)
    for wk in range(52):
        g = ''
        for d in range(7):
            day = start + datetime.timedelta(days=wk * 7 + d)
            if day <= TODAY:
                n = L['days'].get(day.isoformat(), 0)
                g += f'<rect x="{58+wk*21}" y="{366+d*21}" width="17" height="17" rx="4" fill="{ORANGE if n else "#fff"}" fill-opacity="{(.35 if n < 3 else .6 if n < 8 else 1) if n else .07}"/>'
        body += f'<g class="wv" style="animation-delay:{wk*.06:.2f}s">{g}</g>'
    panel('leetcode', 1200, 540, f"LeetCode: {total} solved, contest rating {L['value']}, and submissions over the last year", body, '.wv{animation:wv 5s ease-in-out infinite}@keyframes wv{0%,24%,100%{opacity:1}12%{opacity:.35}}', (ORANGE, RED))

def github():
    G = stats['github']
    start = TODAY - datetime.timedelta(days=TODAY.weekday() + 7 * 51)
    wk = [sum(G['days'].get((start + datetime.timedelta(days=i * 7 + d)).isoformat(), 0) for d in range(7)) for i in range(52)]
    top, body = max(wk) or 1, ''
    for i, n in enumerate(wk):
        h = 6 + 178 * math.sqrt(n / top)
        body += f'<rect class="gb" style="animation-delay:{i*.045:.2f}s" x="{58+i*21}" y="{366-h:.0f}" width="14" height="{h:.0f}" rx="5" fill="url(#gg)"/>'
        d = start + datetime.timedelta(days=i * 7)
        if d.day <= 7 and i < 50:
            body += text(58 + i * 21, 396, d.strftime('%b'), 18, DIM)
    body = f'<defs><linearGradient id="gg" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{CYAN}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient></defs>' + roll(54, 104, G['value'], 72, '#fff') + text(58, 146, 'contributions in the last year', 27, CYAN, SANS, 'start', 600) + body
    panel('github', 1200, 424, f"{G['value']} GitHub contributions in the last year, by week", body, '.gb{transform-box:fill-box;transform-origin:bottom;animation:gb 9s cubic-bezier(.2,.8,.2,1) infinite}@keyframes gb{0%{transform:scaleY(.05)}14%,100%{transform:scaleY(1)}}', (CYAN, PURPLE))

def stack():
    rows = [('FastAPI', 'TinyLink', BLUE), ('OpenTelemetry', 'Barclays', ORANGE), ('Solidity', 'MedChain', PURPLE), ('Spring Boot', 'Eventra', GREEN), ('Flutter', 'ScanCart AI', CYAN), ('OpenCV', 'Glyphly', YELLOW), ('Llama', 'Guardian', RED)]
    body = text(56, 84, 'What I use, and where I used it', 42, '#fff', SANS, 'start', 800)
    for i, (t, w, c) in enumerate(rows):
        y = 148 + i * 60
        pw = len(w) * 13.5 + 46
        x1, x2 = 66 + len(t) * 15.5 + 22, 1144 - pw
        line = f'M{x1:.0f} {y} H{x2:.0f}'
        body += text(58, y + 9, t, 27, INK, SANS, 'start', 700) + f'<path d="{line}" stroke="{c}" stroke-opacity=".22" stroke-width="3"/><path class="ln" style="animation-delay:{i*.18:.2f}s" pathLength="1" d="{line}" stroke="{c}" stroke-width="3"/>' + packet(line, 3.4, -i * .55, '#fff', 6) + f'<rect class="pp" style="animation-delay:{i*.18:.2f}s" x="{x2:.0f}" y="{y-23}" width="{pw:.0f}" height="46" rx="14" fill="{c}"/>' + text(round(x2 + pw / 2), y + 8, w, 23, '#12131d', SANS, 'middle', 700)
    panel('stack', 1200, 560, 'Technologies and where I used them: ' + ', '.join(f'{a} in {b}' if b != 'Barclays' else f'{a} at {b}' for a, b, _ in rows), body, '.ln{stroke-dasharray:1;animation:ln 9s ease-in-out infinite}@keyframes ln{0%{stroke-dashoffset:1}22%,100%{stroke-dashoffset:0}}.pp{transform-box:fill-box;transform-origin:center;animation:pp 9s ease-out infinite}@keyframes pp{0%,17%{transform:scale(.94)}23%{transform:scale(1.07)}28%,100%{transform:scale(1)}}')

def awards():
    items = [('3x', 'ICPC', 'Regionalist', GREEN), ('3x', 'Gold Medalist', 'CSE, SSN', YELLOW), ('1st', 'Datathon', 'SSN, 2025', ORANGE), ('Semi', 'Flipkart GRiD 8.0', 'Semi-finalist, 2026', CYAN), ('Final', 'SAP Hackfest', 'Regional finalist, 2025', PURPLE)]
    body = ''
    for i, (big, a, b, c) in enumerate(items):
        x = 40 + i * 226
        body += f'<clipPath id="w{i}"><rect x="{x}" y="40" width="212" height="220" rx="20"/></clipPath><g class="fl" style="animation-delay:-{i*.9}s"><g clip-path="url(#w{i})"><rect x="{x}" y="40" width="212" height="220" fill="#fff" fill-opacity=".07"/><rect x="{x}" y="40" width="212" height="6" fill="{c}"/><rect class="sn" style="animation-delay:{i*.35}s" x="{x-130}" y="20" width="70" height="280" fill="#fff" fill-opacity=".16" transform="skewX(0)"/></g><rect x="{x}" y="40" width="212" height="220" rx="20" fill="none" stroke="{c}" stroke-opacity=".55" stroke-width="2"/>' + text(x + 22, 134, big, 64, c, SANS, 'start', 800) + text(x + 22, 190, a, 22.5, '#fff', SANS, 'start', 700) + text(x + 22, 222, b, 18, DIM) + '</g>'
    panel('awards', 1200, 300, 'Awards: 3x ICPC Regionalist, 3x CSE Gold Medalist, Datathon winner, Flipkart GRiD 8.0 semi-finalist, SAP Hackfest regional finalist', body, '.fl{animation:fl 6s ease-in-out infinite}@keyframes fl{50%{transform:translateY(-8px)}}.sn{animation:sn 6s ease-in-out infinite}@keyframes sn{0%,20%{transform:translateX(0) skewX(-18deg)}55%,100%{transform:translateX(480px) skewX(-18deg)}}', (YELLOW, GREEN))

def card(slug, name, tag, c, scene, css='', label=''):
    tags = ''.join(text(48, 236 + i * 42, t, 31, DIM) for i, t in enumerate(tag))
    save('card-' + slug, f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" role="img" aria-label="{name}: {' '.join(tag)}. {label}">
<defs><clipPath id="c"><rect width="1200" height="400" rx="22"/></clipPath></defs>
<style>{CSS}{HT}{css}{CALM}</style><g clip-path="url(#c)"><rect width="1200" height="400" fill="#12131d"/>{halftone(760, 22, 8)}
{text(46, 172, name, 74, c, SANS, 'start', 800)}{tags}<g transform="translate(610 0)">{scene}</g></g><rect x="1.5" y="1.5" width="1197" height="397" rx="22" fill="none" stroke="#3b4261" stroke-width="2"/></svg>''')

def node(x, y, label, c, w=130, h=54):
    return f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="12" fill="#1f2335" stroke="{c}" stroke-width="2"/>' + text(x, y + 7, label, 20, INK, SANS, 'middle', 600)

BARCLAYS = 'M21.043 3.629a3.235 3.235 0 0 0-1.048-.54 3.076 3.076 0 0 0-.937-.144h-.046c-.413.006-1.184.105-1.701.71a1.138 1.138 0 0 0-.226 1.023.9.9 0 0 0 .555.63s.088.032.228.058c-.04.078-.136.214-.136.214-.179.265-.576.612-1.668.612h-.063c-.578-.038-1.056-.189-1.616-.915-.347-.45-.523-1.207-.549-2.452-.022-.624-.107-1.165-.256-1.6-.1-.29-.333-.596-.557-.742a2.55 2.55 0 0 0-.694-.336c-.373-.12-.848-.14-1.204-.146-.462-.01-.717.096-.878.292-.027.033-.032.05-.068.046-.084-.006-.272-.006-.328-.006-.264 0-.498.043-.721.09-.47.1-.761.295-1.019.503-.12.095-.347.365-.399.653a.76.76 0 0 0 .097.578c.14-.148.374-.264.816-.266.493-.002 1.169.224 1.406.608.336.547.27.99.199 1.517-.183 1.347-.68 2.048-1.783 2.203-.191.026-.38.04-.56.04-.776 0-1.34-.248-1.63-.716a.71.71 0 0 1-.088-.168s.087-.021.163-.056c.294-.14.514-.344.594-.661.09-.353.004-.728-.23-1.007-.415-.47-.991-.708-1.713-.708-.4 0-.755.076-.982.14-.908.256-1.633.947-2.214 2.112-.412.824-.7 1.912-.81 3.067-.11 1.13-.056 2.085.019 2.949.124 1.437.363 2.298.708 3.22a15.68 15.68 0 0 0 1.609 3.19c.09-.094.15-.161.308-.318.188-.19.724-.893.876-1.11.19-.27.51-.779.664-1.147l.15.119c.16.127.252.348.249.592-.003.215-.053.464-.184.922a8.703 8.703 0 0 1-.784 1.818c-.189.341-.27.508-.199.584.015.015.038.03.06.026.116 0 .34-.117.585-.304.222-.17.813-.672 1.527-1.675a15.449 15.449 0 0 0 1.452-2.521c.12.046.255.101.317.226a.92.92 0 0 1 .08.563c-.065.539-.379 1.353-.63 1.94-.425.998-1.208 2.115-1.788 2.877-.022.03-.163.197-.186.227.9.792 1.944 1.555 3.007 2.136.725.408 2.203 1.162 3.183 1.424.98-.262 2.458-1.016 3.184-1.424a17.063 17.063 0 0 0 3.003-2.134c-.05-.076-.13-.158-.183-.23-.582-.763-1.365-1.881-1.79-2.875-.25-.59-.563-1.405-.628-1.94-.028-.221-.002-.417.08-.565.033-.098.274-.218.317-.226.405.884.887 1.73 1.452 2.522.715 1.003 1.306 1.506 1.527 1.674.248.191.467.304.586.304a.07.07 0 0 0 .044-.012c.094-.069.017-.234-.183-.594a9.003 9.003 0 0 1-.786-1.822c-.13-.456-.18-.706-.182-.92-.004-.246.088-.466.248-.594l.15-.118c.155.373.5.919.665 1.147.15.216.685.919.876 1.11.156.158.22.222.308.32a15.672 15.672 0 0 0 1.609-3.19c.343-.923.583-1.784.707-3.222.075-.86.128-1.81.02-2.948-.101-1.116-.404-2.264-.81-3.068-.249-.49-.605-1.112-1.171-1.566z'

def barclays():
    c = '#00aeef'
    s = f'<rect width="1200" height="240" rx="22" fill="#12131d"/><g class="lg"><path transform="translate(56 42) scale(6.5)" fill="{c}" d="{BARCLAYS}"/></g>'
    s += text(258, 104, 'Barclays', 68, '#fff', SANS, 'start', 800) + text(260, 156, 'Software Development Engineer Intern', 38, INK, SANS, 'start', 600) + text(260, 200, 'June to July 2026', 30, DIM)
    save('card-barclays', f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 240" role="img" aria-label="Barclays, Software Development Engineer Intern, June to July 2026">
<defs></defs>
<style>{CSS}.lg{{animation:lg 5s ease-in-out infinite}}@keyframes lg{{50%{{transform:translateY(-6px)}}}}{CALM}</style>{s}<rect x="1.5" y="1.5" width="1197" height="237" rx="22" fill="none" stroke="#3b4261" stroke-width="2"/></svg>''')

def tinylink():
    bars = ''.join(f'<rect class="gr" style="animation-delay:{i*.09:.2f}s" x="{66+i*48}" y="{350-h}" width="30" height="{h}" rx="5" fill="{BLUE if i % 2 else CYAN}"/>' for i, h in enumerate([40, 62, 54, 88, 76, 110, 98, 134, 150]))
    s = (f'<g class="lg"><rect x="30" y="56" width="500" height="60" rx="30" fill="#1f2335" stroke="{DIM}" stroke-opacity=".5" stroke-width="2"/>{text(56, 93, "example.com/articles/2026/launch?ref=mail", 21, DIM, MONO)}</g>'
         f'<g class="st"><rect x="150" y="56" width="260" height="60" rx="30" fill="#1f2335" stroke="{BLUE}" stroke-width="3"/>{text(280, 94, "tinylink/launch", 24, "#fff", MONO, "middle", 700)}</g>'
         f'<path d="M50 351 H510" stroke="#3b4261" stroke-width="2"/>{bars}' + ''.join(packet('M280 118 C280 160 %d 170 %d 215' % (x, x), 2.4, -i * .6, '#fff', 5) for i, x in enumerate([130, 230, 330, 430])))
    card('tinylink', 'TinyLink', ['URL shortener with analytics', 'and paid plans'], BLUE, s,
         '.lg,.st{transform-box:fill-box;transform-origin:center;animation:lg 7s ease-in-out infinite}.st{animation-name:st}@keyframes lg{0%,14%{transform:scaleX(1);opacity:1}26%,96%{transform:scaleX(.5);opacity:0}100%{opacity:1}}@keyframes st{0%,18%{transform:scale(.8);opacity:0}28%,94%{transform:scale(1);opacity:1}100%{opacity:0}}',
         'A long address collapses into a short link and clicks turn into a chart')


def medchain():
    s, ys = '', [70, 156, 242, 328]
    for i, y in enumerate(ys):
        bad = i == 2
        p = f'M112 {y} C190 {y} 200 200 262 200'
        s += f'<path class="dash" d="{p}" fill="none" stroke="{RED if bad else PURPLE}" stroke-opacity=".6" stroke-width="2"/>' + packet(p, 3, -i * .7, RED if bad else GREEN, 7, '0;.1;.7;.78' if bad else '0;.1;.9;1', '0;.62' if bad else '0;1')
        s += f'<rect x="54" y="{y-29}" width="58" height="58" rx="12" fill="#1f2335" stroke="{RED if bad else PURPLE}" stroke-width="2"/><path d="M83 {y-15} V{y+15} M68 {y} H98" stroke="{RED if bad else INK}" stroke-width="7" stroke-linecap="round"/>'
    s += f'<circle class="pu" cx="312" cy="200" r="50" fill="none" stroke="{PURPLE}" stroke-width="2"/><circle cx="312" cy="200" r="50" fill="#1f2335" stroke="{PURPLE}" stroke-width="3"/>{text(312, 207, "FedAvg", 21, "#fff", SANS, "middle", 700)}'
    s += f'<path class="dash" d="M362 200 H440" stroke="{PURPLE}" stroke-width="3"/>' + packet('M362 200 H440', 2, 0, '#fff')
    for i in range(3):
        s += f'<g class="sh" style="animation-delay:{i*.7}s"><rect x="444" y="{84+i*86}" width="92" height="60" rx="10" fill="#1f2335" stroke="{PURPLE}" stroke-width="2.5"/><path d="M460 {106+i*86} H520 M460 {122+i*86} H500" stroke="{INK}" stroke-width="4" stroke-linecap="round"/></g>' + (f'<path d="M490 {144+i*86} V{170+i*86}" stroke="{PURPLE}" stroke-width="4"/>' if i < 2 else '')
    card('medchain', 'MedChain', ['Hospitals train one model', 'without sharing patient data'], PURPLE, s, '', 'Hospitals send model updates, a poisoned update is stopped, and accepted ones are recorded on a chain')


def guardian():
    s = ''
    for i, (w, v, c) in enumerate([(300, 'Safe', GREEN), (350, 'Scam', RED), (270, 'Safe', GREEN)]):
        y = 62 + i * 100
        s += f'<rect x="60" y="{y}" width="{w}" height="72" rx="18" fill="#1f2335" stroke="#3b4261" stroke-width="2"/><path d="M84 {y+27} H{w+20} M84 {y+47} H{w-40}" stroke="{DIM}" stroke-opacity=".7" stroke-width="6" stroke-linecap="round"/>'
        s += f'<g class="v" style="animation-delay:{i*.9}s"><rect x="60" y="{y}" width="{w}" height="72" rx="18" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-width="3"/><rect x="440" y="{y+14}" width="100" height="44" rx="22" fill="{c}"/>{text(490, y+44, v, 23, "#13141f", SANS, "middle", 700)}</g>'
    s += f'<g><animateTransform attributeName="transform" type="translate" dur="6s" repeatCount="indefinite" keyTimes="0;.5;1" values="0 40;0 360;0 360"/><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;.5;.55;1" values="1;1;0;0"/><rect x="30" y="-46" width="410" height="46" fill="{ORANGE}" fill-opacity=".13"/><rect x="30" width="410" height="4" rx="2" fill="{ORANGE}"/></g>'
    card('guardian', 'Guardian', ['Offline scam and network', 'threat detection on Arm'], ORANGE, s,
         '.v{animation:v 6s linear infinite}@keyframes v{0%,14%{opacity:0}18%,80%{opacity:1}85%,100%{opacity:0}}', 'A scanner passes over messages and marks one as a scam')


def vitasync():
    ecg = 'M20 120 H130 L150 120 L166 84 L186 168 L208 40 L230 150 L246 120 H330 L346 120 L362 84 L382 168 L404 40 L426 150 L442 120 H560'
    s = f'<path d="{ecg}" fill="none" stroke="{RED}" stroke-opacity=".18" stroke-width="4"/><path d="{ecg}" pathLength="1" fill="none" stroke="{RED}" stroke-width="5" stroke-linejoin="round" stroke-dasharray=".22 .78"><animate attributeName="stroke-dashoffset" from="1.22" to=".22" dur="3s" repeatCount="indefinite"/></path>'
    s += f'<g class="hb"><path d="M112 332 C40 282 52 218 88 218 C104 218 112 232 112 240 C112 232 120 218 136 218 C172 218 184 282 112 332 Z" fill="{RED}"/></g>'
    for i, t in enumerate(['Morning dose', 'Afternoon dose', 'Evening dose']):
        y = 204 + i * 56
        s += f'<rect x="220" y="{y}" width="320" height="46" rx="12" fill="#1f2335" stroke="#3b4261" stroke-width="2"/>{text(278, y+31, t, 22, INK)}<circle cx="248" cy="{y+23}" r="14" fill="none" stroke="{GREEN}" stroke-width="2.5"/><path class="dw" style="animation-delay:{i*.9}s" pathLength="1" d="M241 {y+23} L246 {y+29} L256 {y+17}" fill="none" stroke="{GREEN}" stroke-width="4" stroke-linecap="round"/>'
    card('vitasync', 'VitaSync', ['Personal health app with a', 'multilingual assistant'], RED, s,
         '.hb{transform-box:fill-box;transform-origin:center;animation:hb 1.5s ease-in-out infinite}@keyframes hb{0%,40%,100%{transform:scale(1)}12%{transform:scale(1.14)}24%{transform:scale(1.02)}32%{transform:scale(1.1)}}', 'A heartbeat line runs while daily doses are ticked off')

def glyphly():
    a = 'M206 132 C150 84 82 140 88 212 C94 284 178 280 204 200 L212 128 C204 190 200 262 246 252'
    pts = [(206, 132), (150, 84), (82, 140), (88, 212), (94, 284), (178, 280), (204, 200), (212, 128), (246, 252)]
    s = f'<g transform="rotate(-4 160 200)"><rect x="34" y="40" width="250" height="300" rx="8" fill="#e6e9f5"/>' + ''.join(f'<path d="M34 {90+i*42} H284" stroke="{BLUE}" stroke-opacity=".25" stroke-width="2"/>' for i in range(6))
    s += f'<path class="dw" pathLength="1" d="{a}" fill="none" stroke="#3d59a1" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/><g class="sh" style="animation-delay:1.6s">' + ''.join(f'<path d="M{pts[i][0]} {pts[i][1]} L{pts[i+1][0]} {pts[i+1][1]}" stroke="{RED}" stroke-width="2"/>' for i in (0, 2, 3, 5)) + ''.join(f'<rect x="{x-6}" y="{y-6}" width="12" height="12" fill="#fff" stroke="{RED}" stroke-width="3"/>' for x, y in pts) + '</g></g>'
    s += f'<path class="dash" d="M304 196 H352" stroke="{YELLOW}" stroke-width="4"/>' + packet('M300 196 H356', 1.6, 0, YELLOW)
    for i, ch in enumerate('Aa Bb Cc'.split()):
        s += f'<g class="sh" style="animation-delay:{2+i*.4}s"><rect x="370" y="{52+i*98}" width="164" height="84" rx="14" fill="#1f2335" stroke="{YELLOW}" stroke-width="2.5"/><text x="452" y="{114+i*98}" font-family="\'Segoe Print\',\'Bradley Hand\',\'Comic Sans MS\',cursive" font-size="52" fill="{YELLOW}" text-anchor="middle">{ch}</text></g>'
    card('glyphly', 'Glyphly', ['Turns a photo of handwriting', 'into an installable font'], YELLOW, s, '', 'A handwritten letter is traced into curves and becomes a font')

def scancart():
    s = f'<g transform="rotate(-5 140 190)"><path d="M60 96 H196 L238 140 V300 H60 Z" fill="#1f2335" stroke="{CYAN}" stroke-width="3" stroke-linejoin="round"/><circle cx="196" cy="134" r="9" fill="#13141f" stroke="{CYAN}" stroke-width="3"/>{text(84, 178, "Rice 1 kg", 24, DIM)}{text(84, 238, "Rs 120", 44, "#fff", SANS, "start", 800)}<path d="M84 262 V284 M94 262 V284 M100 262 V284 M112 262 V284 M118 262 V284 M130 262 V284 M142 262 V284 M148 262 V284 M160 262 V284" stroke="{DIM}" stroke-width="4"/><rect x="44" width="212" height="5" rx="2" fill="{GREEN}"><animate attributeName="y" values="92;300;92" dur="3.2s" repeatCount="indefinite"/></rect></g>'
    s += f'<path class="dash" d="M262 196 H308" stroke="{CYAN}" stroke-width="4"/>' + packet('M258 196 H312', 1.6, 0, CYAN)
    s += f'<rect x="322" y="50" width="222" height="300" rx="16" fill="#1f2335" stroke="#3b4261" stroke-width="2"/>{text(344, 90, "Live bill", 24, "#fff", SANS, "start", 700)}'
    for i, (n, p) in enumerate([('Rice', 120), ('Milk', 56), ('Soap', 45)]):
        s += f'<g class="sh" style="animation-delay:{i*.9}s">{text(344, 138+i*42, n, 23, INK)}{text(522, 138+i*42, p, 23, INK, MONO, "end")}</g>'
    s += f'<path d="M344 246 H522" stroke="#3b4261" stroke-width="2"/>{text(344, 288, "Total", 25, CYAN, SANS, "start", 700)}' + roll(462, 288, '221', 32, CYAN, 1) + f'<rect x="344" y="310" width="178" height="12" rx="6" fill="#13141f"/><rect x="344" y="310" height="12" rx="6" fill="{GREEN}"><animate attributeName="width" dur="8s" repeatCount="indefinite" keyTimes="0;.15;.3;.45;.94;1" values="0;60;92;124;124;0"/></rect>'
    card('scancart', 'ScanCart AI', ['Scan price tags and know the', 'total before checkout'], CYAN, s, '', 'A price tag is scanned and items add up on a live bill')

def nexus():
    pts = [(24, 250), (70, 226), (112, 240), (156, 190), (200, 206), (244, 150), (288, 168), (332, 112), (372, 84)]
    line = 'M' + ' L'.join(f'{x} {y}' for x, y in pts)
    s = f'<rect x="4" y="44" width="390" height="312" rx="18" fill="#1f2335" stroke="#3b4261" stroke-width="2"/>{text(28, 88, "Portfolio", 24, "#fff", SANS, "start", 700)}'
    s += ''.join(f'<path d="M24 {y} H374" stroke="#fff" stroke-opacity=".07" stroke-width="2"/>' for y in (130, 180, 230, 280))
    s += f'<path d="{line} V310 H24 Z" fill="{GREEN}" fill-opacity=".13"/><path class="nl" pathLength="1" d="{line}" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>' + packet(line, 7, 0, '#fff', 8, '0;.02;.95;1')
    for i, (t, c) in enumerate([('Buy BTC', GREEN), ('Sell ETH', RED), ('Watch SOL', YELLOW)]):
        s += f'<g class="fl" style="animation-delay:-{i*1.5}s"><rect x="414" y="{78+i*88}" width="146" height="60" rx="16" fill="#1f2335" stroke="{c}" stroke-width="2"/>{text(487, 116+i*88, t, 23, c, SANS, "middle", 700)}</g>'
    card('nexus', 'Nexus Finance', ['Practice crypto trading', 'at live market prices'], GREEN, s, '.nl{stroke-dasharray:1;animation:nl 7s ease-in-out infinite}@keyframes nl{0%{stroke-dashoffset:1}85%,100%{stroke-dashoffset:0}}.fl{animation:fl 4.5s ease-in-out infinite}@keyframes fl{50%{transform:translateY(-8px)}}', 'A portfolio line climbs beside buy, sell and watch actions')

def eventra():
    rnd = random.Random(5)
    q = ''
    for r in range(9):
        for c in range(9):
            corner = (r < 3 and c < 3) or (r < 3 and c > 5) or (r > 5 and c < 3)
            if not corner and rnd.random() < .5:
                q += f'<rect x="{338+c*17}" y="{112+r*17}" width="15" height="15" rx="3"/>'
    for r, c in ((0, 0), (0, 6), (6, 0)):
        q += f'<path fill-rule="evenodd" d="M{338+c*17} {112+r*17} h49 v49 h-49 Z m12 12 v25 h25 v-25 Z"/><rect x="{357+c*17}" y="{131+r*17}" width="11" height="11"/>'
    s = f'<g class="tk"><path d="M20 74 H284 A16 16 0 0 0 316 74 H514 A18 18 0 0 1 532 92 V304 A18 18 0 0 1 514 322 H316 A16 16 0 0 0 284 322 H20 A18 18 0 0 1 2 304 V92 A18 18 0 0 1 20 74 Z" fill="#1f2335" stroke="{ORANGE}" stroke-width="3"/><path d="M300 104 V296" stroke="{ORANGE}" stroke-opacity=".5" stroke-width="3" stroke-dasharray="8 9"/>'
    s += text(30, 130, 'Event pass', 32, '#fff', SANS, 'start', 800) + text(30, 168, 'Seat A12, Hall 1', 22, DIM)
    s += f'<g fill="#fff">{q}</g><rect x="326" width="178" height="5" rx="2" fill="{ORANGE}"><animate attributeName="y" values="104;268;104" dur="3.6s" repeatCount="indefinite"/></rect>'
    s += f'<g class="ok"><rect x="28" y="220" width="212" height="58" rx="29" fill="{GREEN}"/><path d="M52 249 l10 10 l18 -20" fill="none" stroke="#12131d" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>{text(96, 257, "Checked in", 24, "#12131d", SANS, "start", 700)}</g></g>'
    card('eventra', 'Eventra', ['Run an event from sign-up', 'to QR check-in'], ORANGE, s, '.tk{animation:tk 6s ease-in-out infinite}@keyframes tk{50%{transform:translateY(-8px)}}.ok{transform-box:fill-box;transform-origin:center;animation:ok 3.6s ease-out infinite}@keyframes ok{0%,40%{transform:scale(.9);opacity:.3}52%{transform:scale(1.08);opacity:1}60%,100%{transform:scale(1);opacity:1}}', 'A ticket QR code is scanned and the guest is checked in')

# ================================================================ divider, footer
def highlights():
    D, s = '#12131d', ''
    for x, c, big, l1, l2 in [(0, BLUE, 'President', 'NetSy, SSN', 'Networks and student research'), (610, ORANGE, 'Winner', 'SSN Datathon 2025', 'First place')]:
        s += f'<rect x="{x}" width="590" height="214" rx="14" fill="{D}" stroke="#3b4261" stroke-width="2"/>' + text(x + 34, 92, big, 72, c, SANS, 'start', 800) + text(x + 36, 144, l1, 34, '#fff', SANS, 'start', 700) + text(x + 36, 184, l2, 28, INK)
    rows = [('Deputy Lead, Competitive Programming', 'SSN Coding Club', BLUE), ('Semi-finalist', 'Flipkart GRiD 8.0, 2026', ORANGE),
            ('Webmaster', 'Computer Society of India', BLUE), ('Regional finalist', 'SAP Hackfest 2025', ORANGE),
            ('Event Head', 'Association of Computer Engineers', BLUE), ('Placement and Alumni Rep', 'IEEE Computational Intelligence Society', BLUE)]
    for i, (t, o, c) in enumerate(rows):
        x, y = 610 * (i % 2), 236 + 132 * (i // 2)
        s += f'<rect x="{x}" y="{y}" width="590" height="110" rx="14" fill="{D}" stroke="#3b4261" stroke-width="2"/>' + text(x + 34, y + 50, t, 27, c, SANS, 'start', 700) + text(x + 34, y + 88, o, 26, INK)
    save('highlights', f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 1204 616" role="img" aria-label="Leadership and hackathon results">{s}</svg>''')

def extras():
    save('divider', f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 30" role="presentation"><defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" x2="600" y1="0" y2="0" spreadMethod="reflect"><stop stop-color="{BLUE}"/><stop offset=".35" stop-color="{CYAN}"/><stop offset=".7" stop-color="{PURPLE}"/><stop offset="1" stop-color="{RED}"/><animateTransform attributeName="gradientTransform" type="translate" values="0 0;1200 0" dur="6s" repeatCount="indefinite"/></linearGradient><linearGradient id="f" x1="0" x2="1"><stop stop-color="#000"/><stop offset=".25" stop-color="#fff"/><stop offset=".75" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="m"><rect width="1200" height="30" fill="url(#f)"/></mask></defs><rect y="13" width="1200" height="4" rx="2" fill="url(#g)" mask="url(#m)"/></svg>""")
    def wave(y, h):
        return f'M0 {y} ' + ' '.join(f'q150 -{h} 300 0 t300 0' for _ in range(4)) + ' V260 H0 Z'
    save('footer', f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 260" role="img" aria-label="Anyone can make it work once. Engineering is making it work every time."><defs>{AURORA}<clipPath id="c"><rect width="1200" height="260" rx="26"/></clipPath></defs>
<style>{DRIFT}.w{{animation:w 10s linear infinite}}.w2{{animation:w 15s linear infinite reverse}}@keyframes w{{to{{transform:translateX(-600px)}}}}{CALM}</style><g clip-path="url(#c)"><rect width="1200" height="260" fill="#12131d"/>
<ellipse class="m1" cx="240" cy="60" rx="460" ry="190" fill="url(#a1)"/><ellipse class="m2" cx="940" cy="70" rx="460" ry="200" fill="url(#a2)"/><ellipse class="m3" cx="620" cy="240" rx="480" ry="150" fill="url(#a3)"/><rect width="1200" height="260" fill="#12131d" fill-opacity=".55"/>
<path class="w2" d="{wave(206, 40)}" fill="{PURPLE}" fill-opacity=".3"/><path class="w" d="{wave(226, 34)}" fill="{CYAN}" fill-opacity=".28"/>
{text(600, 88, 'Anyone can make it work once.', 38, INK, SANS, 'middle', 600)}{text(600, 140, 'Engineering is making it work every time.', 40, '#fff', SANS, 'middle', 800)}</g></svg>""")

def ratings():
    css = '.l{stroke-dasharray:1;animation:d 9s ease-in-out infinite}.e{transform-box:fill-box;transform-origin:center;animation:r 2.4s ease-out infinite}@keyframes d{0%{stroke-dashoffset:1}35%,100%{stroke-dashoffset:0}}@keyframes r{from{transform:scale(1);opacity:.9}to{transform:scale(3.4);opacity:0}}' + CALM
    out, alt = '', []
    for i, (k, name, c) in enumerate([('leetcode', 'LeetCode', ORANGE), ('codeforces', 'Codeforces', CYAN), ('codechef', 'CodeChef', YELLOW), ('atcoder', 'AtCoder', '#73daca')]):
        x0, vals = i * 303, stats[k]['history']
        lo, hi = min(vals), max(vals)
        pts = [(x0 + 24 + 236 * j / (len(vals) - 1), 292 - 84 * (v - lo) / ((hi - lo) or 1)) for j, v in enumerate(vals)]
        d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
        ex, ey = pts[-1]
        alt.append(f'{name} {stats[k]["value"]} {tier(k)}')
        out += (f'<defs><linearGradient id="a{i}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{c}" stop-opacity=".45"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient><radialGradient id="b{i}" cx=".2" cy="0" r="1"><stop stop-color="{c}" stop-opacity=".2"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'
                f'<rect x="{x0+1}" y="1" width="289" height="318" rx="18" fill="#13141f"/><rect x="{x0+1}" y="1" width="289" height="318" rx="18" fill="url(#b{i})" stroke="{c}" stroke-opacity=".5" stroke-width="2"/>'
                + text(x0 + 24, 46, name, 24, DIM) + roll(x0 + 22, 112, stats[k]['value'], 62, c, i * .4) + text(x0 + 24, 154, tier(k), 23, INK)
                + f'<path d="{d} L{ex:.1f} 306 L{x0+24} 306 Z" fill="url(#a{i})"/><path class="l" pathLength="1" d="{d}" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>'
                f'<circle class="e" cx="{ex:.1f}" cy="{ey:.1f}" r="6" fill="none" stroke="{c}" stroke-width="2"/><circle cx="{ex:.1f}" cy="{ey:.1f}" r="6" fill="#fff"/>')
    save('rating-history', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" role="img" aria-label="Contest rating history: {", ".join(alt)}"><style>{css}</style>{out}</svg>')

for f in (header, ratings, leetcode, github, awards, barclays, tinylink, medchain, guardian, nexus, eventra, vitasync, glyphly, scancart, highlights, extras):
    f()
print('ok')
