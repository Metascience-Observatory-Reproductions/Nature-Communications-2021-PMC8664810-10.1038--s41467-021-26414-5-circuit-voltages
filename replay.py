"""Regenerate the floor values in sheet 'Fig. 4(c)-(d)' with NumPy and compare every cell.

Recipe (MATLAB default stream = NumPy RandomState(5489)):
    u = RandomState(5489).random_sample(405)
    noise_SS = 0.0001 + 0.0009 * u[205:305]   # one draw per sheet row 4..103, shared by SS corner/edge/bulk
    noise_ST = 0.0001 + 0.0009 * u[305:405]   # one draw per sheet row 4..103, shared by ST corner/edge/bulk

Per cell: 'equal'  = published equals the row's draw (|diff| <= TOL),
          'above'  = published > draw (the draw plus something else: not reproduced),
          'below'  = published < draw (would contradict the recipe).
Exit status is non-zero unless no cell is 'below' and exactly the expected number of cells per column
are 'equal' (EXPECTED, fixed when the sheet was first analysed).
Writes compare.csv. Uses only NumPy and the standard library.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CSV = HERE / 'Nature-Communications-2021-PMC8664810-10.1038--s41467-021-26414-5-circuit-voltages.csv'
TOL = 1e-15            # published cells carry 15 significant digits (~1e-19 absolute at 1e-4..1e-3)
EXPECTED = {'SS corner': 52, 'SS edge': 57, 'SS bulk': 59, 'ST corner': 43, 'ST edge': 54, 'ST bulk': 73}

u = np.random.RandomState(5489).random_sample(405)
noise = {'SS': 0.0001 + 0.0009 * u[205:305], 'ST': 0.0001 + 0.0009 * u[305:405]}

rows = list(csv.DictReader(open(CSV, encoding='utf-8')))
assert len(rows) == 100 and [int(r['sheet_row']) for r in rows] == list(range(4, 104))

out = [{'sheet_row': r['sheet_row'], 'SS Frequency (Hz)': r['SS Frequency (Hz)'],
        'ST Frequency (Hz)': r['ST Frequency (Hz)']} for r in rows]
tally, bad = {}, []
for blk in ('SS', 'ST'):
    for col in ('corner', 'edge', 'bulk'):
        key = f'{blk} {col}'
        t = tally[key] = {'equal': 0, 'above': 0, 'below': 0}
        for i, r in enumerate(rows):
            pub, gen = float(r[key]), float(noise[blk][i])
            d = pub - gen
            state = 'equal' if abs(d) <= TOL else ('above' if d > 0 else 'below')
            t[state] += 1
            if state == 'below':
                bad.append((key, r['sheet_row']))
            out[i][f'{key}_published'] = r[key]
            out[i][f'{key}_generated'] = repr(gen)
            out[i][f'{key}_diff'] = '0' if pub == gen else f'{d:.2e}'

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)

n_eq = n_exp = 0
for key, t in tally.items():
    print(f"{key:10s} equal to the row's draw: {t['equal']:3d} of 100 (expected {EXPECTED[key]}); "
          f"above the draw: {t['above']:3d}; below: {t['below']}")
    n_eq += t['equal'] if t['equal'] == EXPECTED[key] else 0
    n_exp += EXPECTED[key]
ok = n_eq == n_exp and not bad
print()
print(f"{n_eq} of {n_exp} expected cells equal to the generated draw"
      f" ({sum(t['above'] for t in tally.values())} other cells lie above their row's draw; see README 'Not explained').")
sys.exit(0 if ok else 1)
