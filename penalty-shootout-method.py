#!/usr/bin/env python3
"""Rebuild FootballDream's first-kick study from exact public CC0 input files.

python3 scripts/research/penalty_shootout_first_kick.py --input-dir /path/to/downloaded/csvs
Without --input-dir, downloads the two pinned CSVs from the upstream GitHub repository.
Standalone: python3 penalty-shootout-method.py --out-dir ./study-output
Outputs deliberately contain aggregate football results only; no user data.
"""
import argparse
import csv
import hashlib
import io
import json
import math
import pathlib
import urllib.request
from collections import defaultdict

COMMIT = 'ca84241bb3eed854a1956a2fab442fe4daad40dd'
BASE = f'https://raw.githubusercontent.com/martj42/international_results/{COMMIT}/'
HASHES = {'results.csv': 'c1773d3e75629ceaa8215f09173f00a9053c04ecfb6bd1beb0b76080b1528dfb',
          'shootouts.csv': '15b2015cbdf8c4cb35f1a529e7769ee8ef2314ba575cb036512a3f49e993d23e'}
HOME = pathlib.Path(__file__).resolve().parent
ROOT = HOME.parents[1] if HOME.name == 'research' and HOME.parent.name == 'scripts' else pathlib.Path.cwd()


def load_rows(name, local):
    payload = (local / name).read_bytes() if local else urllib.request.urlopen(BASE + name, timeout=45).read()
    actual = hashlib.sha256(payload).hexdigest()
    if actual != HASHES[name]:
        raise ValueError(f'{name}: unexpected SHA-256 {actual}; refusing to calculate')
    return list(csv.DictReader(io.StringIO(payload.decode('utf-8-sig'))))


def key(row):
    return (row['date'], *sorted((row['home_team'], row['away_team'])))


def wilson(wins, n):
    if n == 0:
        return None, None, None
    z = 1.959963984540054
    p = wins / n
    denominator = 1 + z*z/n
    mid = (p + z*z/(2*n))/denominator
    half = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / denominator
    return p * 100, 100 * (mid-half), 100 * (mid+half)


def summary(label, rows):
    available = [(s, r) for s, r in rows if s['first_shooter']]
    wins = sum(s['first_shooter'] == s['winner'] for s, r in available)
    n = len(available)
    rate, lower, upper = wilson(wins, n)
    return dict(group=label, matched=len(rows), known=n, missing=len(rows)-n,
                firstWins=wins, secondWins=n-wins, rate=rate, lo=lower, hi=upper)


def calculate(results, shootouts):
    index = defaultdict(list)
    for r in results:
        index[key(r)].append(r)
    seen, joined = {}, []
    excluded = dict(exactDuplicate=0, ambiguousOrUnmatched=0, conflictingIdentity=0)
    for row in shootouts:
        k = key(row)
        if k in seen:
            if seen[k] != row:
                raise ValueError(f'Conflicting shootout duplicate: {k}')
            excluded['exactDuplicate'] += 1
            continue
        seen[k] = row
        teams = {row['home_team'], row['away_team']}
        if len(teams) != 2 or row['winner'] not in teams or (row['first_shooter'] and row['first_shooter'] not in teams):
            excluded['conflictingIdentity'] += 1
            continue
        if len(index[k]) != 1:
            excluded['ambiguousOrUnmatched'] += 1
            continue
        joined.append((row, index[k][0]))
    known = [(s, r) for s, r in joined if s['first_shooter']]
    groups = defaultdict(list)
    for row in joined:
        groups[row[1]['tournament']].append(row)
    tournaments = sorted((summary(label, rows) for label, rows in groups.items()), key=lambda x: (-x['known'], x['group']))
    major_names = ['African Cup of Nations','FIFA World Cup','Copa América','UEFA Euro','AFC Asian Cup','Gold Cup']
    display_names = ['AFCON finals','FIFA World Cup finals tournament','Copa América','UEFA EURO finals tournament','AFC Asian Cup finals','CONCACAF Gold Cup']
    comparisons = [summary(d, groups[n]) for n,d in zip(major_names,display_names)]
    comparisons.append(summary('All other competitions', [p for p in joined if p[1]['tournament'] not in major_names]))
    eras = [summary(label, [(s,r) for s,r in joined if start <= int(s['date'][:4]) <= end]) for label,start,end in [('Before 2000',1800,1999),('2000–2009',2000,2009),('2010–2019',2010,2019),('2020–2026',2020,2026)]]
    single_draw = [(s,r) for s,r in joined if r['home_score']==r['away_score']]
    overall = summary('All matched competitions', joined)
    sensitivity = summary('Drawn individual match score only', single_draw)
    assert sum(x['known'] for x in comparisons) == overall['known']
    assert sum(x['firstWins'] for x in comparisons) == overall['firstWins']
    assert sum(x['known'] for x in eras) == overall['known']
    assert sum(x['matched'] for x in tournaments) == overall['matched']
    assert len(shootouts) == sum(excluded.values()) + overall['matched']
    return dict(commit=COMMIT, inputs=HASHES, sourceRows=len(shootouts), resultRows=len(results), excluded=excluded,
                firstKnown=min(s['date'] for s,r in known), lastKnown=max(s['date'] for s,r in known),
                overall=overall, sensitivity=sensitivity, era=eras, competition=comparisons, tournaments=tournaments,
                nonDrawKnown=sum(r['home_score']!=r['away_score'] for s,r in known))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input-dir', type=pathlib.Path)
    p.add_argument('--out-dir', type=pathlib.Path, help='write JSON and CSV together here (for standalone use)')
    args=p.parse_args()
    data=calculate(load_rows('results.csv',args.input_dir), load_rows('shootouts.csv',args.input_dir))
    # Assertions on this known data snapshot prevent accidental changes to published results.
    assert (data['sourceRows'],data['overall']['matched'],data['overall']['known'],data['overall']['firstWins']) == (734,733,268,141)
    assert (data['sensitivity']['known'],data['sensitivity']['firstWins']) == (263,137)
    output=(args.out_dir/'penaltyFirstKick.json') if args.out_dir else ROOT/'frontend/src/data/research/penaltyFirstKick.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    dest=(args.out_dir/'penalty-shootout-first-kick.csv') if args.out_dir else ROOT/'frontend/public/research/penalty-shootout-first-kick.csv'
    dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['breakdown','group','matched_shootouts','first_team_known','first_team_unknown','first_team_wins','second_team_wins','first_team_win_pct','wilson_95_lower_pct','wilson_95_upper_pct','source_commit'])
        for breakdown, rows in [('overall',[data['overall']]),('sensitivity',[data['sensitivity']]),('competition_group',data['competition']),('era',data['era']),('specific_tournament',data['tournaments'])]:
            for r in rows:
                pct=lambda x:'' if x is None else f'{x:.6f}'
                writer.writerow([breakdown,r['group'],r['matched'],r['known'],r['missing'],r['firstWins'],r['secondWins'],pct(r['rate']),pct(r['lo']),pct(r['hi']),COMMIT])
    print(json.dumps({k:data[k] for k in ('sourceRows','excluded','firstKnown','lastKnown','overall','sensitivity','competition','era','nonDrawKnown')},indent=2))

if __name__=='__main__':
    main()
