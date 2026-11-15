"""Transcribe sheet 'Fig. 4(c)-(d)' of the supplementary spreadsheet into the CSV used by replay.py.

Needs `xlrd` and the spreadsheet in sources/ (not committed). The committed CSV is its output.
"""
import csv
from pathlib import Path
import xlrd

HERE = Path(__file__).resolve().parent
SRC = HERE / 'sources' / '41467_2021_26414_MOESM2_ESM.xls'
OUT = HERE / 'Nature-Communications-2021-PMC8664810-10.1038--s41467-021-26414-5-circuit-voltages.csv'

s = xlrd.open_workbook(str(SRC)).sheet_by_name('Fig. 4(c)-(d)')
# sheet layout: row 1 = block titles (A: SS effect, M: ST effect), row 3 = column names, rows 4-103 = data
head = ['sheet_row'] + [f'{b} {n}' for b, c0 in (('SS', 0), ('ST', 12)) for n in
                         [s.cell_value(2, c0 + k) for k in range(4)]]
with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(head)
    for r in range(3, s.nrows):
        row = [r + 1] + [repr(s.cell_value(r, c)) for c in (0, 1, 2, 3, 12, 13, 14, 15)]
        w.writerow(row)
print('wrote', OUT.name, s.nrows - 3, 'rows')
