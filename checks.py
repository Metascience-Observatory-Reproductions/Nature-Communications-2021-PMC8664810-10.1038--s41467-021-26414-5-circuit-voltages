"""Consistency checks on sheet 'Fig. 4(c)-(d)' that need no generator (except the draw vector used to
split each cell into 'floor' and 'remainder'; the draws come from NumPy's seed-5489 stream)."""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'Nature-Communications-2021-PMC8664810-10.1038--s41467-021-26414-5-circuit-voltages.csv')))
col = lambda k: np.array([float(r[k]) for r in rows])
u = np.random.RandomState(5489).random_sample(405)
draw = {'SS': 0.0001 + 0.0009 * u[205:305], 'ST': 0.0001 + 0.0009 * u[305:405]}
TOL = 1e-15
names = ('corner', 'edge', 'bulk')
rem = {}   # remainder = published - draw
for b in ('SS', 'ST'):
    for n in names:
        rem[(b, n)] = col(f'{b} {n}') - draw[b]
floor = {k: np.abs(v) <= TOL for k, v in rem.items()}

print('1. Floor cells: published equals the row\'s draw to 1e-15 (a chance match has probability ~2e-12 per cell)')
for k in floor:
    v = col(f'{k[0]} {k[1]}')[floor[k]]
    print(f'   {k[0]} {k[1]:6s}: {floor[k].sum():3d} of 100 cells; range {v.min():.6f}..{v.max():.6f} mV;'
          f' draws in [0.0001, 0.001): {bool(((v >= 1e-4) & (v < 1e-3)).all())}')
print(f'   total {sum(f.sum() for f in floor.values())} of 600 cells')

print('2. The three columns of a block share one floor value per row')
for b in ('SS', 'ST'):
    allthree = floor[(b, 'corner')] & floor[(b, 'edge')] & floor[(b, 'bulk')]
    twoplus = (floor[(b, 'corner')].astype(int) + floor[(b, 'edge')] + floor[(b, 'bulk')]) >= 2
    ex = [int(rows[i]['sheet_row']) for i in np.where(allthree)[0][:3]]
    print(f'   {b}: corner = edge = bulk to the last digit in {allthree.sum()} of 100 rows '
          f'(e.g. sheet rows {ex}); at least two columns share the value in {twoplus.sum()} rows')

print('3. Cells that are not floor cells never fall below the row\'s draw')
for k, v in rem.items():
    nf = ~floor[k]
    print(f'   {k[0]} {k[1]:6s}: {nf.sum():3d} cells above the draw; smallest remainder {v[nf].min():.3e} mV; '
          f'cells below the draw: {(v < -TOL).sum()}')

print('4. Non-floor cells below 0.001 mV (inside the draw range, but not equal to the draw)')
for k, v in rem.items():
    pub = col(f'{k[0]} {k[1]}')
    idx = np.where((~floor[k]) & (pub < 1e-3))[0]
    print(f'   {k[0]} {k[1]:6s}: {len(idx)}' + ''.join(f' [row {rows[i]["sheet_row"]}: remainder {rem[k][i]:.6e}]' for i in idx))

print('5. Remainders (published - draw) repeat across rows and columns')
for b in ('SS', 'ST'):
    allr = np.concatenate([rem[(b, n)][~floor[(b, n)]] for n in names])
    r12 = np.round(allr, 10)
    vals, cnt = np.unique(r12, return_counts=True)
    print(f'   {b}: {len(allr)} non-floor cells hold {len(vals)} distinct remainders (rounded to 1e-10 mV); '
          f'{(cnt > 1).sum()} of them occur more than once (max {cnt.max()} times)')
    sets = [set(np.round(rem[(b, n)][~floor[(b, n)]], 10)) for n in names]
    print(f'      shared between corner and edge: {len(sets[0] & sets[1])}; corner and bulk: {len(sets[0] & sets[2])};'
          f' edge and bulk: {len(sets[1] & sets[2])}')
ex = [(rows[i]['sheet_row'], rem[('SS', 'bulk')][i]) for i in range(94, 100) if not floor[('SS', 'bulk')][i]]
print('   SS bulk remainders in the last sheet rows (round to 4 decimals):', ', '.join(f'row {r}: {x:.10f}' for r, x in ex))

print('6. Frequency columns')
f1, f2 = col('SS Frequency (Hz)'), col('ST Frequency (Hz)')
lin = np.linspace(1e6, 5e6, 100)
print(f'   SS and ST frequency columns identical: {bool((f1 == f2).all())}; {f1[0]:.0f}..{f1[-1]:.0f} Hz, 100 rows;'
      f' max |f - linspace(1e6, 5e6, 100)| = {np.abs(f1 - lin).max():.2f} Hz')

print('7. Where each curve peaks (Methods give the resonance frequency f0 = 2.77 MHz and an input of 2.77 MHz)')
for b in ('SS', 'ST'):
    for n in names:
        v = col(f'{b} {n}'); i = v.argmax()
        print(f'   {b} {n:6s}: maximum {v[i]:.4f} mV at {f1[i]:.0f} Hz (sheet row {rows[i]["sheet_row"]})')

print('8. Stream positions (0-based): SS floor draws 205-304, ST floor draws 305-404; see scan_sheets.py for draws 0-204 and the other sheets')
