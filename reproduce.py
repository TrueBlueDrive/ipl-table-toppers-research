"""IPL playoff paths v1. Python 3.9+, standard library. No network or match redistribution.
Contains information from Cricsheet, https://cricsheet.org/downloads/
ODC-BY 1.0 https://opendatacommons.org/licenses/by/1-0/
Run python3 reproduce.py /path/to/ipl_json.zip > seasons.csv
"""
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from zipfile import ZipFile

# Manual league ranks, independent of match order. See README for tie breaks.
LEADERS = 'RCB DD CSK KXIP CSK GL MI SRH MI MI DC GT GT KKR PBKS RCB'.split()
NAMES = {
    'Royal Challengers Bangalore': 'RCB', 'Royal Challengers Bengaluru': 'RCB',
    'Delhi Daredevils': 'DD', 'Delhi Capitals': 'DC', 'Chennai Super Kings': 'CSK',
    'Kings XI Punjab': 'KXIP', 'Punjab Kings': 'PBKS', 'Mumbai Indians': 'MI',
    'Sunrisers Hyderabad': 'SRH', 'Gujarat Lions': 'GL', 'Gujarat Titans': 'GT',
    'Kolkata Knight Riders': 'KKR', 'Rajasthan Royals': 'RR',
    'Rising Pune Supergiant': 'RPS', 'Lucknow Super Giants': 'LSG',
}
START = 2011
SNAPSHOT = '841b98290a08bdf2a063a9f4d6342fb2363ff246491ed3db4c571bddb6ea2a79'

def winner(info):
    outcome = info['outcome']
    if outcome.get('result') == 'tie':
        return outcome.get('eliminator') or outcome.get('bowl_out')
    return outcome.get('winner')

def points(info):
    team = winner(info)
    if team:
        if team not in info['teams']:
            raise ValueError('Unknown winner')
        return {team: 2}
    if info['outcome'].get('result') not in ('no result','tie','abandoned'):
        raise ValueError('Unrecognised result')
    return dict.fromkeys(info['teams'], 1)

def path(year, matches, first):
    league = Counter()
    appearances = Counter()
    rounds = {}
    for match in matches:
        stage = match['event'].get('stage')
        if not stage:
            if match['dates'][0] == '2025-05-08':
                continue  # PBKS-DC interrupted, replayed on May 24
            appearances.update(match['teams'])
            league.update(points(match))
            continue
        if stage in rounds or not winner(match):
            raise ValueError(f'{year}: duplicate or undecided playoff')
        pair = {NAMES[t] for t in match['teams']}
        win = NAMES[winner(match)]
        if len(pair)!=2 or win not in pair:
            raise ValueError('Invalid playoff')
        rounds[stage] = (win, (pair-{win}).pop())
    q, back = rounds['Qualifier 1']
    other, fourth = rounds.get('Eliminator') or rounds['Elimination Final']
    second, out = rounds['Qualifier 2']
    cup, runner = rounds['Final']
    if len(rounds)!=4 or len({q,back,other,fourth})!=4 or {back,other}!={second,out} or {q,second}!={cup,runner}:
        raise ValueError(f'{year}: invalid bracket')
    if first not in {q,back}:
        raise ValueError('Leader missing from Q1')
    # Zero-ball abandonments absent from this snapshot. All clubs had
    # the same scheduled league length within each of these seasons.
    expected = 16 if year in (2012,2013) else 14
    missing = {t:expected-n for t,n in appearances.items() if expected!=n}
    if any(n<0 for n in missing.values()) or sum(missing.values())!={2011:2,2012:4,2015:2,2017:2,2024:6,2025:2}.get(year,0):
        raise ValueError(f'{year}: check coverage before crediting abandonments')
    league.update(missing)
    totals = {NAMES.get(t,t):n for t,n in league.items()}
    two = back if first==q else q
    if totals[first]!=max(totals.values()) or totals[two]<max(v for t,v in totals.items() if t!=first):
        raise ValueError(f'{year}: check missing matches / points / rank')
    return [year,first,two,totals[first],totals[two],q,back,second,cup,runner,
            'Title' if cup==first else 'Final loss' if runner==first else 'Q2 loss',
            int(second==back),int(cup==back)]

def run(archive):
    if hashlib.sha256(Path(archive).read_bytes()).hexdigest()!=SNAPSHOT:
        print('Archive differs. Verify revisions before using results.',file=sys.stderr)
    seasons = defaultdict(list)
    with ZipFile(archive) as z:
        files = [p for p in z.namelist() if p.endswith('.json')]
        if len(set(files))!=len(files):
            raise ValueError('Duplicate path')
        for f in sorted(files):
            info = json.loads(z.read(f))['info']
            year = int(info['dates'][0][:4])
            if info['event']['name']=='Indian Premier League' and START<=year<=2026:
                seasons[year].append(info)
    writer = csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow('year,first,second,points_first,points_second,q1_win,q1_loss,q2_win,champion,runner_up,leader_exit,rematch,reversal'.split(','))
    for year, first in enumerate(LEADERS, START):
        writer.writerow(path(year,seasons[year],first))
    print(sum(map(len,seasons.values())), 'matches read',file=sys.stderr)

if __name__=='__main__':
    run(sys.argv[1])
