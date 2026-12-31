"""Draws the flip-dot artwork: header, project cards and data panels.
Run from the repository root, after build_art.py: python scripts/flipdots.py
Add "header" to draw only the header."""
import base64, datetime, json, math, sys

BLUE, CYAN, PURPLE, GREEN, ORANGE, RED, YELLOW, INK, DIM = '#7aa2f7 #7dcfff #bb9af7 #9ece6a #ff9e64 #f7768e #e0af68 #c0caf5 #a9b1d6'.split()
CARD, BOARD, LINE = '#12131d', '#1a1b26', '#3b4261'
SHAPES = '''0 01110 10001 10011 10101 11001 10001 01110
1 00100 01100 00100 00100 00100 00100 01110
2 01110 10001 00001 00010 00100 01000 11111
3 11111 00010 00100 00010 00001 10001 01110
4 00010 00110 01010 10010 11111 00010 00010
5 11111 10000 11110 00001 00001 10001 01110
6 00110 01000 10000 11110 10001 10001 01110
7 11111 00001 00010 00100 01000 01000 01000
8 01110 10001 10001 01110 10001 10001 01110
9 01110 10001 10001 01111 00001 00010 01100
A 01110 10001 10001 11111 10001 10001 10001
B 11110 10001 10001 11110 10001 10001 11110
H 10001 10001 10001 11111 10001 10001 10001
I 01110 00100 00100 00100 00100 00100 01110
N 10001 11001 10101 10101 10011 10001 10001
R 11110 10001 10001 11110 10100 10010 10001
S 01111 10000 10000 01110 00001 00001 11110
V 10001 10001 10001 10001 10001 01010 00100
X 10001 10001 01010 00100 01010 10001 10001'''
FONT = {line[0]: line[2:].split() for line in SHAPES.splitlines()}
FONT[' '] = ['000'] * 7
BASE = "text{font-family:'Segoe UI',Helvetica,Arial,sans-serif}.x,.y{transform-box:fill-box;transform-origin:center}"
CALM = '@media(prefers-reduced-motion:reduce){*{animation:none!important}}'

stats = json.load(open('scripts/stats.json', encoding='utf-8'))
def stat(who, label): return next(s['value'] for s in stats[who]['stats'] if s['label'] == label)
def tier(who): return stats[who]['label'].split('\u00b7')[-1].strip()
def photo(path): return 'data:image/jpeg;base64,' + base64.b64encode(open(path, 'rb').read()).decode()
def text(x, y, s, size, fill=INK, weight=600, anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def box(c, r, w, h): return [(x, y) for y in range(r, r + h) for x in range(c, c + w)]
def word(s, c0=0, r0=0):
    lines = ['0'.join(FONT[ch][r] for ch in s) for r in range(7)]
    return [(c0 + c, r0 + r) for r, line in enumerate(lines) for c, on in enumerate(line) if on == '1']
def frame(w, h, x=0, y=0):
    return f'<rect x="{x + 1}" y="{y + 1}" width="{w - 2}" height="{h - 2}" rx="22" fill="{CARD}" stroke="{LINE}" stroke-width="2"/>'
def save(name, w, h, label, css, body):
    open(f'assets/{name}.svg', 'w', encoding='utf-8', newline='\n').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">\n<style>{BASE}{css}{CALM}</style>\n{body}\n</svg>\n')

class Dots:
    """A grid of dots. still() never moves, add() flips on at second a and off at second b, wave() turns over once per loop."""
    def __init__(self, x, y, pitch, size):
        self.x, self.y, self.pitch, self.size, self.frames, self.out = x, y, pitch, size, {}, []
    def path(self, cells):
        return ''.join(f'M{self.x + self.pitch * c} {self.y + self.pitch * r}h.01' for c, r in cells)
    def groups(self, cells):
        """One path per column or per row, so every dot turns on its own centre."""
        cols, rows = {c for c, _ in cells}, {r for _, r in cells}
        i, axis = (0, 'x') if len(cols) < len(rows) else (1, 'y')
        return [(axis, [k for k in cells if k[i] == n]) for n in sorted(rows if i else cols)]
    def still(self, cells, colour, opacity=1):
        self.out.append(f'<path stroke="{colour}" stroke-opacity="{opacity}" d="{self.path(cells)}"/>')
    def add(self, cells, colour, a=None, b=None, opacity=1, rest=None):
        """rest: shown when motion is switched off. Default: only dots that stay on."""
        a, b = a and round(a, 2), b and round(b, 2)
        hidden = '' if (b is None if rest is None else rest) else ' h'
        for axis, group in self.groups(cells):
            name = self.frames.setdefault((axis, a, b), f'f{len(self.frames)}')
            self.out.append(f'<path class="{axis} {name}{hidden}" stroke="{colour}" stroke-opacity="{opacity}" d="{self.path(group)}"/>')
    def wave(self, cells, colour, at=0, step=.05):
        for i, (axis, group) in enumerate(self.groups(cells)):
            self.out.append(f'<path class="{axis} w{axis}" style="animation-delay:{at + i * step:.2f}s" stroke="{colour}" d="{self.path(group)}"/>')
    def css(self):
        out = '.h{transform:scale(0)}'
        for k in 'xy':
            if any(f' w{k}"' in p for p in self.out):
                out += f'.w{k}{{animation:w{k} 8s linear infinite}}@keyframes w{k}{{0%,2.6%,100%{{transform:none}}1.3%{{transform:scale{k.upper()}(0)}}}}'
        at = lambda s: f'{s / 8 * 100:.4g}%'
        for (k, a, b), name in self.frames.items():
            on, off, end = '{transform:none}', f'{{transform:scale{k.upper()}(0)}}', 7.6 if b is None else b
            start = f'0%{on}' if a is None else f'0%,{at(a)}{off}{at(a + .1)}{on}'
            finish = f'98%{off}100%{on}' if a is None else f'100%{off}'
            out += f'\n.{name}{{animation:{name} 8s linear infinite}}@keyframes {name}{{{start}{at(end)}{on}{at(end + .1)}{off}{finish}}}'
        return out + '\n'
    def svg(self):
        return f'<g fill="none" stroke-width="{self.size}" stroke-linecap="round">\n' + '\n'.join(self.out) + '\n</g>'

# ---------------------------------------------------------------- header
def hero():
    d, name = Dots(66, 126, 12, 11.4), word('HARIVANSH B')
    d.out.append(f'<path class="glow" stroke="{BLUE}" stroke-width="26" filter="url(#b)" d="{d.path(name)}"/>')
    d.still(box(0, 0, 65, 7), INK, .07)
    for r in range(7):
        d.out.append(f'<path class="y n" style="animation-delay:{r * .14:.2f}s" stroke="#fff" d="{d.path([k for k in name if k[1] == r])}"/>')
    lines = ['Traces requests across microservices', 'Keeps bad data out of shared models', 'Catches scams with the internet off', 'Turns handwriting into fonts']
    turns = '\n'.join(f'<g class="y t{" h" if i else ""}" style="animation-delay:{i * 3}s">{text(60, 272, s, 42, CYAN)}</g>' for i, s in enumerate(lines))
    tiles = ''
    for i, (value, label, colour) in enumerate([('3x ICPC', 'Regionalist', CYAN), (stats['leetcode']['value'], 'LeetCode', ORANGE),
                                                (stats['codeforces']['value'], 'Codeforces', GREEN), ('9.205', 'CGPA of 10', PURPLE)]):
        x = 60 + i * 274
        tiles += (f'<rect x="{x}" y="376" width="258" height="116" rx="16" fill="{CARD}" fill-opacity=".62" stroke="{colour}" stroke-width="2"/>'
                  f'<g class="y v" style="animation-delay:{i * .25}s">{text(x + 20, 428, value, 48, "#fff", 800)}</g>{text(x + 20, 474, label, 40, colour)}\n')
    lights = [(210, 90, 470, 280, BLUE, .75), (930, 150, 500, 320, PURPLE, .85), (600, 520, 560, 260, CYAN, .6)]
    glows = '\n'.join(f'<ellipse class="g{i}" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#a{i})"/>' for i, (x, y, rx, ry, _, _) in enumerate(lights))
    grads = '\n'.join(f'<radialGradient id="a{i}"><stop stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for i, (*_, c, o) in enumerate(lights))
    css = f'''
.h{{transform:scaleY(0)}}
.n{{animation:n 6s linear infinite}}.t{{animation:t 12s linear infinite backwards}}.v{{animation:v 6s linear infinite}}
.glow{{animation:gl 4s ease-in-out infinite}}
.g0{{animation:g 13s ease-in-out infinite alternate}}.g1{{animation:g 17s ease-in-out infinite alternate-reverse}}.g2{{animation:g 15s ease-in-out infinite alternate}}
.p{{transform-origin:1010px 190px;animation:p 4.5s ease-out infinite}}.q{{animation-delay:2.25s}}
@keyframes n{{0%{{transform:none;stroke:#fff}}1.5%{{transform:scaleY(0);stroke:#fff}}1.6%{{transform:scaleY(0);stroke:{CYAN}}}3%,14%{{transform:none;stroke:{CYAN}}}15.5%{{transform:scaleY(0);stroke:{CYAN}}}15.6%{{transform:scaleY(0);stroke:#fff}}17%,100%{{transform:none;stroke:#fff}}}}
@keyframes t{{0%{{transform:scaleY(0)}}1.5%,23.5%{{transform:none}}25%,100%{{transform:scaleY(0)}}}}
@keyframes v{{0%,3%,100%{{transform:none}}1.5%{{transform:scaleY(0)}}}}
@keyframes gl{{0%,100%{{opacity:.7}}50%{{opacity:1}}}}
@keyframes g{{from{{transform:translate(-90px,-30px)}}to{{transform:translate(130px,40px)}}}}
@keyframes p{{from{{transform:none;opacity:.8}}to{{transform:scale(1.5);opacity:0}}}}
'''
    save('header', 1200, 520, f"Harivansh B, software engineer. 3x ICPC Regionalist, LeetCode {stats['leetcode']['value']}, Codeforces {stats['codeforces']['value']}, CGPA 9.205 of 10.", css, f'''<defs>
{grads}
<filter id="b" x="-10%" y="-80%" width="120%" height="260%"><feGaussianBlur stdDeviation="15"/></filter>
<filter id="s" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="16"/></filter>
<clipPath id="c"><rect width="1200" height="520" rx="24"/></clipPath><clipPath id="f"><circle cx="1010" cy="190" r="112"/></clipPath>
</defs>
<g clip-path="url(#c)"><rect width="1200" height="520" fill="{CARD}"/>
{glows}
{text(60, 84, 'Software Engineer', 40)}
{d.svg()}
{turns}
{text(60, 332, 'B.E. Computer Science, SSN, 2027', 40)}
<circle class="glow" cx="1010" cy="190" r="124" fill="none" stroke="{CYAN}" stroke-width="26" filter="url(#s)"/>
<g fill="none" stroke="{CYAN}" stroke-width="3"><circle class="p" cx="1010" cy="190" r="118"/><circle class="p q" cx="1010" cy="190" r="118"/></g>
<image href="{photo('scripts/avatar.jpg')}" x="898" y="78" width="224" height="224" clip-path="url(#f)"/>
<circle cx="1010" cy="190" r="115" fill="none" stroke="#fff" stroke-width="6"/>
{tiles}</g>''')

# ---------------------------------------------------------------- project cards: a board of 22 by 17 dots on a flat dark card
def card(slug, name, colour, lines, label, scene):
    d = Dots(742, 42, 20, 15)
    off = ''.join(f'M742 {42 + 20 * r}h420' for r in range(17))
    d.out.append(f'<path stroke="{DIM}" stroke-opacity=".1" stroke-dasharray=".01 19.99" d="{off}"/>')
    scene(d)
    if len(name) == 2:
        words = [text(44, 126, name[0], 104, colour, 800), text(44, 230, name[1], 104, colour, 800), text(50, 318, lines[0], 48)]
    else:
        words = [text(44, 168, name[0], 128, colour, 800), text(50, 250, lines[0], 48), text(50, 312, lines[1], 48)]
    save(slug, 1200, 404, f"{' '.join(name)}. {label}", d.css(),
         '\n'.join([frame(1200, 404), *words, f'<rect x="716" y="16" width="468" height="372" rx="14" fill="{BOARD}"/>', d.svg()]))

def medchain(d):
    cross = lambda r: [(2, r - 1), (1, r), (2, r), (3, r), (2, r + 1)]
    d.still(cross(2) + cross(6) + cross(14), INK)
    d.still(cross(10), RED)
    d.still(box(9, 0, 1, 17), DIM, .5)
    d.still(box(12, 1, 3, 15), PURPLE)
    for i in range(8):
        t = .6 + .3 * i
        d.add([(4 + i, r) for r in (2, 6, 14)], GREEN, t, t + .3)
        if i < 4: d.add([(4 + i, 10)], RED, t, t + .3)
    d.add([(8, 10)], RED, 1.8)
    d.add(box(12, 1, 3, 15), GREEN, 3.1)
    for i in range(3):
        if i: d.add(box(18, 5 * i, 2, 2), CYAN, 3.8 + .7 * i)
        d.add(box(17, 2 + 5 * i, 4, 3), CYAN, 3.8 + .7 * i)

def guardian(d):
    for r, colour in ((1, GREEN), (6, RED), (11, GREEN)):
        d.still(box(1, r, 14, 4), DIM, .6)
        for c in range(1, 15): d.add(box(c, r, 1, 4), colour, .35 + .15 * c)
    for c in range(22): d.add(box(c, 0, 1, 17), INK, .2 + .15 * c, .35 + .15 * c)
    d.add(box(18, 5, 2, 4) + box(18, 10, 2, 1), RED, 3.7)

def tinylink(d):
    d.still(box(1, 2, 6, 2), INK)
    for c in range(20, 6, -1): d.add(box(c, 2, 1, 2), INK, None, .4 + .08 * (20 - c))
    d.add(box(1, 2, 6, 2), CYAN, 1.7)
    for i, h in enumerate((2, 4, 3, 6, 8)):
        for k in range(h): d.add(box(1 + 4 * i, 15 - k, 3, 1), BLUE, 2.1 + .1 * (i + k))

def glyphly(d):
    lean = (3, 3, 2, 2, 1, 1, 0)
    big = [(2 * c + x + lean[r], 1 + 2 * r + y) for c, r in word('A') for x in (0, 1) for y in (0, 1)]
    for c in range(13): d.add([k for k in big if k[0] == c], INK, .3 + .15 * c)
    d.add([k for k in box(14, 3, 7, 11) if k[0] in (14, 20) or k[1] in (3, 13)], YELLOW, 2.6)
    d.add(word('A', 15, 5), YELLOW, 3.4)

def eventra(d):
    code = []
    for u, v in box(0, 0, 11, 11):
        near = [(u - a, v - b) for a, b in ((0, 0), (8, 0), (0, 8)) if -1 <= u - a <= 3 and -1 <= v - b <= 3]
        lit = near[0] in box(0, 0, 3, 3) and near[0] != (1, 1) if near else (2 * u + 3 * v) % 5 < 2
        if lit: code.append((u + 1, v + 3))
    d.still(code, INK)
    for start, colour in ((.3, GREEN), (3.8, RED)):
        for i in range(11): d.add(box(0, 3 + i, 13, 1), colour, start + .15 * i, start + .15 * i + .15)
    d.add([(14, 8), (15, 9), (16, 10), (17, 9), (18, 8), (19, 7), (20, 6)], GREEN, 2, 3.7, rest=True)
    d.add([(14 + i, 5 + i) for i in range(7)] + [(20 - i, 5 + i) for i in range(7) if i != 3], RED, 5.5, rest=False)

def nexus(d):
    for c, r in enumerate((12, 11, 12, 10, 9, 10, 8, 9, 7, 8, 6, 7, 5, 6, 4, 5, 3, 4, 3, 2, 3, 1)):
        d.add(box(c, r + 1, 1, 16 - r), GREEN, .3 + .15 * c, opacity=.25)
        d.add([(c, r)], GREEN, .3 + .15 * c)

def vitasync(d):
    for c, r in enumerate((5, 5, 5, 4, 5, 6, 1, 9, 5, 5, 5) * 2): d.add([(c, r)], RED, .2 + .12 * c)
    for i in range(3):
        d.still(box(2 + 7 * i, 12, 3, 3), DIM, .6)
        d.add(box(2 + 7 * i, 12, 3, 3), GREEN, 3.1 + .7 * i)

def scancart(d):
    tag = [k for k in box(1, 3, 8, 11) if k[0] in (1, 8) or k[1] in (3, 13)]
    d.still(tag + [(6, 5)] + box(3, 9, 4, 1) + box(3, 11, 3, 1), INK)
    for i in range(3):
        for k in range(9): d.add(box(2, 4 + k, 6, 1), GREEN, .3 + 1.4 * i + .13 * k, .43 + 1.4 * i + .13 * k)
        d.add(box(11, 3 + 3 * i, 5, 1) + box(18, 3 + 3 * i, 3, 1), INK, 1.5 + 1.4 * i)
    d.add(box(11, 12, 10, 2), CYAN, 4.9)

def cards():
    card('medchain', ['MedChain'], PURPLE, ['One model, many hospitals,', 'no shared patient data'], 'Hospitals send model updates, an outlier is stopped, the rest are averaged and recorded on a chain.', medchain)
    card('guardian', ['Guardian'], ORANGE, ['Catches scams', 'with no internet'], 'A scanner crosses three messages and marks one as a scam.', guardian)
    card('tinylink', ['TinyLink'], BLUE, ['Short links with', 'click analytics'], 'A long link shrinks to a short one and a click chart fills.', tinylink)
    card('glyphly', ['Glyphly'], YELLOW, ['Your handwriting', 'as a font'], 'A handwritten letter becomes a font character.', glyphly)
    card('eventra', ['Eventra'], ORANGE, ['Sign-up to', 'QR check-in'], 'A QR pass is accepted once and refused the second time.', eventra)
    card('nexus', ['Nexus', 'Finance'], GREEN, ['Practice crypto trading'], 'A price line climbs one step at a time.', nexus)
    card('vitasync', ['VitaSync'], RED, ['Family health,', 'seven languages'], 'A heartbeat runs while three doses are ticked off.', vitasync)
    card('scancart', ['ScanCart', 'AI'], CYAN, ['Total before checkout'], 'A price tag is scanned and lines add up on a bill.', scancart)

# ---------------------------------------------------------------- data panels
def ratings():
    body, css, alt = '', '', []
    for i, (who, name, colour) in enumerate([('leetcode', 'LeetCode', ORANGE), ('codeforces', 'Codeforces', CYAN), ('codechef', 'CodeChef', YELLOW), ('atcoder', 'AtCoder', GREEN)]):
        x, y, past = i % 2 * 610, i // 2 * 330, stats[who]['history']
        lo, hi = min(past), max(past)
        num, plot = Dots(x + 34, y + 96, 14, 11), Dots(x + 32, y + 226, 15, 10)
        num.wave(word(stats[who]['value']), colour, i * .3)
        plot.still(box(0, 0, 36, 5), DIM, .1)
        for c, v in enumerate(past[-36:]): plot.wave([(c, 4 - round(4 * (v - lo) / ((hi - lo) or 1)))], colour, 1 + c * .06)
        body += '\n'.join([frame(590, 310, x, y), text(x + 28, y + 60, name, 44, '#fff', 700), text(x + 562, y + 60, tier(who), 40, colour, 600, 'end'), num.svg(),
                           text(x + 562, y + 138, len(past), 56, '#fff', 800, 'end'), text(x + 562, y + 180, 'contests', 40, INK, 600, 'end'), plot.svg()])
        css = num.css()
        alt.append(f"{name} {stats[who]['value']}, {tier(who)}, {len(past)} contests")
    save('ratings', 1200, 640, 'Contest ratings. ' + '. '.join(alt), css, body)

def weeks(days):
    """The last 52 weeks, Monday first, as lists of daily counts."""
    today = datetime.datetime.now(datetime.timezone.utc).date()
    first = today - datetime.timedelta(days=today.weekday() + 7 * 51)
    return [[days.get((first + datetime.timedelta(days=7 * w + d)).isoformat(), 0) for d in range(7)] for w in range(52)]

def leetcode():
    L = stats['leetcode']
    total = sum(p['value'] for p in L['split'])
    num, year = Dots(66, 62, 17, 13), Dots(65, 420, 21, 15)
    num.wave(word(str(total)), ORANGE)
    body = [frame(1200, 580), num.svg(), text(490, 98, 'solved on LeetCode', 54, '#fff', 700),
            text(490, 158, f"{stat('leetcode', 'Contest standing')}, {stat('leetcode', 'Longest streak').replace(' days', '-day')} longest streak", 40, ORANGE)]
    for i, (part, colour) in enumerate(zip(L['split'], (GREEN, YELLOW, RED))):
        bar = Dots(250, 226 + 60 * i, 25, 19)
        bar.still(box(0, 0, 30, 1), DIM, .1)
        for c in range(round(30 * part['value'] / total)): bar.wave([(c, 0)], colour, i * .4 + c * .05)
        body += [text(58, 240 + 60 * i, part['label'], 40, colour), bar.svg(), text(1142, 240 + 60 * i, part['value'], 40, '#fff', 700, 'end')]
    year.still(box(0, 0, 52, 7), DIM, .1)
    for w, week in enumerate(weeks(L['days'])):
        year.wave([(w, d) for d, n in enumerate(week) if n], ORANGE, 2 + w * .06, 0)
    save('leetcode', 1200, 580, f"{total} LeetCode problems solved: " + ', '.join(f"{p['value']} {p['label'].lower()}" for p in L['split']) + '. Days with a submission over the last year.', year.css(), '\n'.join(body + [year.svg()]))

def github():
    G = stats['github']
    count = G['value'].replace(',', '')
    num, year, x = Dots(66, 62, 17, 13), Dots(65, 214, 21, 15), 86 + 17 * (6 * len(count) - 1)
    num.wave(word(count), CYAN)
    year.still(box(0, 0, 52, 9), DIM, .1)
    sums = [sum(week) for week in weeks(G['days'])]
    for w, n in enumerate(sums):
        h = math.ceil(9 * n / max(max(sums), 1))
        year.wave(box(w, 9 - h, 1, h), CYAN, w * .06, 0)
    save('github', 1200, 420, f"{G['value']} GitHub contributions in the last year, by week.", year.css(),
         '\n'.join([frame(1200, 420), num.svg(), text(x, 98, 'GitHub contributions', 54, '#fff', 700), text(x, 158, 'in the last year, week by week', 40, CYAN), year.svg()]))

def awards():
    body = []
    for x, colour, title, lines in [(0, GREEN, 'ICPC Regionalist', ['Chennai 2025 and 2026', 'Amritapuri 2025']), (610, YELLOW, 'CSE Gold Medalist', ['Semesters 3, 4 and 5', 'SSN'])]:
        d = Dots(x + 40, 48, 12, 9.5)
        d.wave(word('3X'), colour, x / 610)
        body += [frame(590, 266, x), d.svg(), text(x + 184, 102, title, 42, '#fff', 700)] + [text(x + 32, 188 + 50 * i, s, 40) for i, s in enumerate(lines)]
    for i, (place, event, year, colour) in enumerate([('Winner', 'SSN Datathon', '2025', ORANGE), ('Semi-finalist', 'Flipkart GRiD 8.0', '2026', CYAN), ('Finalist', 'SAP Hackfest', 'Regional, 2025', PURPLE)]):
        x = i * 406
        body += [frame(388, 224, x, 286), text(x + 28, 350, place, 50, colour, 800), text(x + 28, 416, event, 40, '#fff'), text(x + 28, 472, year, 40)]
    save('awards', 1200, 510, '3x ICPC Regionalist: Chennai 2025, Amritapuri 2025, Chennai 2026. 3x CSE Gold Medalist: semesters 3, 4 and 5. Winner, SSN Datathon 2025. Semi-finalist, Flipkart GRiD 8.0, 2026. Regional finalist, SAP Hackfest 2025.', d.css(), '\n'.join(body))

def leadership():
    body = []
    for i, (logo, role, club, since) in enumerate([
            ('netsy', 'President', 'NetSy, networks and student research', 'Jul 2026'), ('coding-club', 'Deputy Lead, Competitive Programming', 'SSN Coding Club', 'Jul 2025'),
            ('csi', 'Webmaster', 'Computer Society of India', 'Aug 2026'), ('ace', 'Event Head', 'Association of Computer Engineers', 'Jul 2026'),
            ('ieee-cis', 'Student Placement and Alumni Representative', 'IEEE Computational Intelligence Society', 'Jul 2026')]):
        y = i * 156
        body += [frame(1200, 144, 0, y), f'<clipPath id="k{i}"><rect x="24" y="{y + 24}" width="96" height="96" rx="12"/></clipPath>',
                 f'<image href="{photo(f"scripts/logos/{logo}.jpg")}" x="24" y="{y + 24}" width="96" height="96" clip-path="url(#k{i})"/>',
                 text(146, y + 64, role, 44, BLUE, 700), text(146, y + 114, club, 40), text(1170, y + 114, since, 40, DIM, 600, 'end')]
    save('leadership', 1200, 768, 'Leadership roles at SSN, each with its start date', '', '\n'.join(body))

def quote():
    d = Dots(48, 194, 24, 13)
    d.still(box(0, 0, 47, 1), DIM, .1)
    for c in range(47): d.add([(c, 0)], GREEN, .2 + .1 * c)
    save('quote', 1200, 240, 'Anyone can make it work once. Engineering is making it work every time.', d.css(), '\n'.join([
        frame(1200, 240), text(600, 76, 'Anyone can make it work once.', 46, DIM, 600, 'middle'), text(600, 142, 'Engineering is making it work every time.', 50, '#fff', 700, 'middle'), d.svg()]))

for draw in (hero,) if 'header' in sys.argv else (hero, cards, ratings, leetcode, github, awards, leadership, quote): draw()
print('artwork drawn in assets/')
