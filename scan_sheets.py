"""Look for the same kind of floor value (0.0001 + 0.0009 * u, seed 5489, first 20000 draws) in every sheet
of the supplementary spreadsheet. Needs `xlrd` and the spreadsheet in sources/ (not committed)."""
from pathlib import Path
import numpy as np
import xlrd

SRC = Path(__file__).resolve().parent / 'sources' / '41467_2021_26414_MOESM2_ESM.xls'
noise = 0.0001 + 0.0009 * np.random.RandomState(5489).random_sample(20000)
order = np.argsort(noise); sn = noise[order]
for s in xlrd.open_workbook(str(SRC)).sheets():
    n_range = 0; hits = []
    for r in range(s.nrows):
        for c in range(s.ncols):
            v = s.cell_value(r, c)
            if isinstance(v, float) and 1e-4 <= v < 1e-3:
                n_range += 1
                i = np.searchsorted(sn, v)
                for j in (i - 1, i):
                    if 0 <= j < len(sn) and abs(sn[j] - v) < 1e-12:
                        hits.append(int(order[j]))
    print(f'{s.name:32s} numeric cells in [0.0001, 0.001): {n_range:3d}; equal to a draw among the first 20000: {len(hits):3d}'
          + (f'; stream positions {min(hits)}..{max(hits)}' if hits else ''))
