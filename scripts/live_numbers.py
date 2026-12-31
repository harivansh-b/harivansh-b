"""Fetches every live number and writes it into README.md and scripts/stats.json.

Run from the repository root: python scripts/live_numbers.py
LeetCode, Codeforces, CodeChef, AtCoder and GitHub are asked directly. The portfolio API fills in
whatever they do not give, and the last good value is kept if a site cannot be reached.
"""
import datetime, html, json, os, re, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

USER, CHEF = 'harivansh_b', 'harivansh_b_6'
CACHE = 'scripts/stats.json'
PORTFOLIO = 'https://harivansh-b.vercel.app/api/profiles?id='
SINCE = (datetime.datetime.now(datetime.timezone.utc).date() - datetime.timedelta(days=371)).isoformat()


def get(url, body=None):
    headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36'}
    if body:
        headers |= {'Content-Type': 'application/json', 'Referer': 'https://leetcode.com'}
    with urllib.request.urlopen(urllib.request.Request(url, body and json.dumps(body).encode(), headers), timeout=25) as r:
        return r.read().decode('utf-8', 'replace')


def leetcode():
    d = json.loads(get('https://leetcode.com/graphql', {'variables': {'u': USER}, 'query': '''query($u:String!){
        matchedUser(username:$u){submitStatsGlobal{acSubmissionNum{difficulty count}}}
        userContestRanking(username:$u){rating topPercentage badge{name}}
        userContestRankingHistory(username:$u){attended rating}}'''}))['data']
    solved = {x['difficulty']: x['count'] for x in d['matchedUser']['submitStatsGlobal']['acSubmissionNum']}
    rank, past = d['userContestRanking'], [round(x['rating']) for x in d['userContestRankingHistory'] if x['attended']]
    return {'value': str(int(rank['rating'])), 'tier': (rank['badge'] or {}).get('name'), 'history': past,
            'split': [{'label': k, 'value': solved[k]} for k in ('Easy', 'Medium', 'Hard')],
            'stats': {'Problems solved': f"{solved['All']:,}", 'Contest standing': f"Top {rank['topPercentage']}%", 'Contests': str(len(past))}}


def codeforces():
    api = 'https://codeforces.com/api/'
    me = json.loads(get(api + 'user.info?handles=' + USER))['result'][0]
    past = [x['newRating'] for x in json.loads(get(api + 'user.rating?handle=' + USER))['result']]
    tries = json.loads(get(api + 'user.status?handle=' + USER))['result']
    solved = {(x['problem'].get('contestId'), x['problem']['index']) for x in tries if x.get('verdict') == 'OK'}
    return {'value': str(me['rating']), 'tier': me['rank'].title(), 'history': past,
            'stats': {'Problems solved': f'{len(solved):,}', 'Highest rating': str(me['maxRating']), 'Rated rounds': str(len(past))}}


def codechef():
    page = get('https://www.codechef.com/users/' + CHEF)
    past = [int(x['rating']) for x in json.loads(re.search(r'all_rating\s*=\s*(\[.*?\]);', page, re.S).group(1))]
    solved = re.search(r'Total Problems Solved:\s*(\d+)', page).group(1)
    return {'value': re.search(r'rating-number"[^>]*>\s*(\d+)', page).group(1), 'history': past,
            'stats': {'Problems solved': solved, 'Rated contests': str(len(past))}}


def atcoder():
    past = [x['NewRating'] for x in json.loads(get(f'https://atcoder.jp/users/{USER}/history/json')) if x['IsRated']]
    solved = json.loads(get('https://kenkoooo.com/atcoder/atcoder-api/v3/user/ac_rank?user=' + USER))['count']
    return {'value': str(past[-1]), 'history': past,
            'stats': {'Problems solved': str(solved), 'Highest rating': str(max(past)), 'Rated contests': str(len(past))}}


def github():
    page = get('https://github.com/users/harivansh-b/contributions')
    dates = {}
    for tag in re.findall(r'<td[^>]*data-date[^>]*>', page):
        dates[re.search(r'\sid="([^"]+)"', tag).group(1)] = re.search(r'data-date="([^"]+)"', tag).group(1)
    tips = re.findall(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>\s*([\d,]+) contributions? on', page)
    days = {dates[i]: int(n.replace(',', '')) for i, n in tips if i in dates}
    return {'value': re.search(r'([\d,]+)\s+contributions?\s+in the last year', page).group(1), 'days': dict(sorted(days.items())), 'stats': {}}


def portfolio(site):
    d = json.loads(get(PORTFOLIO + site))
    return {'value': d['value'], 'label': d['label'], 'stats': d['stats'], 'history': [h[1] for h in d.get('history', [])],
            'split': d.get('split', {}).get('parts', []),
            'days': {k: v for k, v in sorted(d.get('days', {}).items()) if k >= SINCE} if site in ('leetcode', 'github') else {}}


def attempt(job, *args):
    try:
        return job(*args)
    except Exception as e:
        print('could not read', job.__name__, *args, '-', repr(e)[:120])


def number(s):
    return int(re.sub(r'\D', '', str(s)) or 0)


OFFICIAL = {'leetcode': leetcode, 'codeforces': codeforces, 'codechef': codechef, 'atcoder': atcoder, 'github': github}
SITES = [*OFFICIAL, 'geeksforgeeks', 'hackerrank']
stats = json.load(open(CACHE, encoding='utf-8')) if os.path.exists(CACHE) else {}
with ThreadPoolExecutor(12) as pool:
    base = {s: pool.submit(attempt, portfolio, s) for s in SITES}
    direct = {s: pool.submit(attempt, job) for s, job in OFFICIAL.items()}
    base, direct = {s: f.result() for s, f in base.items()}, {s: f.result() for s, f in direct.items()}

for s in SITES:
    new, live = base[s], direct.get(s)
    if new and number(new['value']) > 0:
        stats[s] = {**stats.get(s, {}), **{k: v for k, v in new.items() if v}}
    if live and number(live['value']) > 0 and s in stats:
        tier, fresh = live.pop('tier', None), live.pop('stats')
        stats[s].update({k: v for k, v in live.items() if v})
        for row in stats[s]['stats']:
            row['value'] = fresh.get(row['label'], row['value'])
        if tier:
            stats[s]['label'] = stats[s]['label'].rsplit('\u00b7', 1)[0].rstrip() + ' \u00b7 ' + tier
    print(f"{s:20}{stats[s]['value']:>8}  {'official site' if live else 'portfolio' if new else 'LAST GOOD VALUE'}")
for row in stats.values():
    for key, empty in (('history', []), ('split', []), ('days', {})):
        row.setdefault(key, empty)
json.dump(stats, open(CACHE, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)


def stat(site, label):
    return next(x['value'] for x in stats[site]['stats'] if x['label'] == label)


def tier(site):
    return stats[site]['label'].split('\u00b7')[-1].strip()


# Text between <!--live:name--> and <!--/live--> in README.md
text = {'solved': f"{sum(number(stat(s, 'Problems solved')) for s in ('leetcode', 'codeforces', 'codechef', 'atcoder')):,}",
        'streak': str(number(stat('leetcode', 'Longest streak'))), 'leetcode-tier': tier('leetcode'), 'codeforces-tier': tier('codeforces')}
# Badges, found by their alt text
badges = {'LeetCode rating, live': ('LeetCode', stats['leetcode']['value']), 'Codeforces rating, live': ('Codeforces', stats['codeforces']['value']),
          'CodeChef rating, live': ('CodeChef', stats['codechef']['value']), 'AtCoder rating, live': ('AtCoder', stats['atcoder']['value']),
          'GeeksforGeeks institute rank, live': ('GfG institute rank', stat('geeksforgeeks', 'Institute rank')),
          'HackerRank stars, live': ('HackerRank stars', stat('hackerrank', 'Stars earned'))}

page = before = open('README.md', encoding='utf-8').read()
for name, value in text.items():
    page, n = re.subn(rf'(<!--live:{name}-->).*?(<!--/live-->)', lambda m: m[1] + html.escape(value) + m[2], page)
    print(f'{name:20}{value:>10}  {"written" if n else "NOT IN README"}')
for alt, (label, value) in badges.items():
    url = 'https://img.shields.io/badge/' + '-'.join(urllib.parse.quote(x.replace('-', '--'), safe='') for x in (label, value)) + '-24283b?style='
    page, n = re.subn(rf'<img src="https://img\.shields\.io/[^"]*?[?&]style=([^"]*"[^>]*alt="{re.escape(alt)}")', lambda m: f'<img src="{url}{m[1]}', page)
    print(f'{label:20}{value:>10}  {"written" if n else "NOT IN README"}')
if page != before:
    open('README.md', 'w', encoding='utf-8', newline='\n').write(page)
print('README.md', 'updated' if page != before else 'already up to date')
