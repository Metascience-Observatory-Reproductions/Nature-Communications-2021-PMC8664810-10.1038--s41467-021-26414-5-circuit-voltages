# Reproducing data in "Observation of hybrid higher-order skin-topological effect in non-Hermitian topolectrical circuits" with a random number generator

**Summary**

- In the supplementary spreadsheet, sheet `Fig. 4(c)-(d)` ("The voltages (corner, edge and bulk) with the frequency ... (mV)"), **338 of 600** voltage cells (6 columns × 100 frequencies) are exactly equal to seeded uniform draws `0.0001 + 0.0009*rand`, from MATLAB's default stream (seed 5489; NumPy `RandomState(5489)`).
- One draw vector per block (100 draws) is shared by the three columns (corner, edge, bulk) of that block: stream positions 205–304 for the SS block and 305–404 for the ST block. The other 262 cells are larger than their row's draw; none is smaller.
- The paper presents these sheets as measured voltages: "We also measured the spectra and the voltages (corner, edge, and bulk) frequency dependence for the hybrid second-order ST and SS scenarios." It does not say that any value was generated.
- Where two or all three columns of a row hold the same floor value, they agree to the last printed digit (corner = edge = bulk in 18 SS rows and 22 ST rows).

## Paper

Deyuan Zou, Tian Chen, Wenjing He, Jiacheng Bao, Ching Hua Lee, Houjun Sun, Xiangdong Zhang. "Observation of hybrid higher-order skin-topological effect in non-Hermitian topolectrical circuits". *Nature Communications* 12, 7201 (2021).
DOI: [10.1038/s41467-021-26414-5](https://doi.org/10.1038/s41467-021-26414-5) · Europe PMC: [PMC8664810](https://europepmc.org/article/PMC/PMC8664810)

## Table or Dataset

Supplementary spreadsheet `41467_2021_26414_MOESM2_ESM.xls`, sheet `Fig. 4(c)-(d)`, rows 4–103 (100 frequencies, 1–5 MHz). Columns A–D hold "Frequency (Hz)", "corner", "edge", "bulk" for the SS effect (title in A1: "The voltages (corner, edge and bulk) with the frequency for the hybrid second-order  SS effects(mV)."); columns M–P hold the same for the ST effect (M1: "... second-order ST effects(mV)."). `<name>.csv` is a transcription of the whole sheet, with `SS`/`ST` prefixed to the repeated column names. The article lists two supplementary items, "Supplementary File" and "Source data"; I take MOESM2 (a workbook with one tab per figure) to be the Source Data file (an inference, not checked).

What the paper says:

- Fig. 4 caption title: "The experimentally measured spectra and the voltage (corner, edge, and bulk) dependence on AC driving frequency for the hybrid second-order skin-topological (ST) and skin-skin (SS) effects." Panels: "c, d The voltages (corner, edge, and bulk) with the frequency for the hybrid second-order ST and SS effects."
- Results: "We also measured the spectra and the voltages (corner, edge, and bulk) frequency dependence for the hybrid second-order ST and SS scenarios."
- Methods: "In addition, we also change the frequency of Embedded Controller to measure the voltage signal at the corner, edge, and bulk sites."
- Data availability: "The data generated in our study are provided in the Source data file. Source data are provided with this paper."
- Simulations are described for Fig. 2 and Fig. 5 ("We next perform numerical simulations using LTspice"); I found no statement about simulated or random values for Fig. 4c–d.

## Finding

```matlab
rng('default');                          % Mersenne Twister, seed 5489
r = rand(405, 1);
noiseSS = 0.0001 + 0.0009 * r(206:305);  % 100 values, one per frequency row 4..103
noiseST = 0.0001 + 0.0009 * r(306:405);
% cell(row, column) = noise(row)          in the "floor" cells (338 of 600)
% cell(row, column) = noise(row) + extra  in the others (262 of 600; the extra part is not reproduced)
```

- **Ranges.** Floor cells lie in 0.000114–0.000999 mV, the range of `0.0001 + 0.0009u`; in the other cells the sheet value minus the row's draw is positive (smallest 0.0001 mV). The large values (peaks up to 16.7 mV) are among the "above" cells.
- **Shared draw.** corner, edge and bulk of one block use the same draw in a given row, so rows away from the resonance show identical values in all three columns.
- **Stream positions.** The SS vector is draws 205–304 and the ST vector draws 305–404 (0-based), consecutive, as if two `rand(100,1)` calls followed 205 other draws. Those first 205 draws were not located anywhere in the workbook.
- **Derived columns.** None: all six columns are floor-plus-remainder, and the remainder is not a function of generated values.
- **Disclosure.** The paper does not say these values were simulated or generated.
- The detector had flagged only two runs (SS `bulk` rows 57–77, SS `edge` rows 23–42, 41 cells); `replay.py` extends them to the whole sheet.

Run `python replay.py`; it prints, last line:

```
338 of 338 expected cells equal to the generated draw (262 other cells lie above their row's draw; see README 'Not explained').
```

`octave --no-gui --quiet replay.m` prints `338 of 338 expected cells equal to the generated draw in MATLAB/Octave (262 other cells above their row's draw, 0 below).` Tolerance is 1e-15 mV (cells carry 15 significant digits). "Expected" counts per column (52, 57, 59, 43, 54, 73) were fixed in the script; it fails if any cell is below its draw.

## Published vs generated values

First five and last five rows (sheet rows 4–8 and 99–103), from `compare.csv`, shown to 9 decimals (the files hold full precision). **Bold** = published value is not equal to the draw (extra part present). All 100 rows are in `compare.csv`.

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">SS Frequency (Hz)</th><th colspan="2">SS corner</th><th colspan="2">SS edge</th><th colspan="2">SS bulk</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>4</td><td>1000000</td><td>0.000945101</td><td>0.000945101</td><td>0.000945101</td><td>0.000945101</td><td><b>0.002858245</b></td><td>0.000945101</td></tr>
<tr><td>5</td><td>1040400</td><td>0.000888349</td><td>0.000888349</td><td>0.000888349</td><td>0.000888349</td><td><b>0.008413379</b></td><td>0.000888349</td></tr>
<tr><td>6</td><td>1080810</td><td>0.000595141</td><td>0.000595141</td><td>0.000595141</td><td>0.000595141</td><td><b>0.040324750</b></td><td>0.000595141</td></tr>
<tr><td>7</td><td>1121210</td><td>0.000660228</td><td>0.000660228</td><td>0.000660228</td><td>0.000660228</td><td><b>0.027635548</b></td><td>0.000660228</td></tr>
<tr><td>8</td><td>1161620</td><td>0.000628340</td><td>0.000628340</td><td><b>0.001138512</b></td><td>0.000628340</td><td><b>0.010576685</b></td><td>0.000628340</td></tr>
<tr><td>99</td><td>4838380</td><td>0.000153657</td><td>0.000153657</td><td>0.000153657</td><td>0.000153657</td><td><b>0.023153657</b></td><td>0.000153657</td></tr>
<tr><td>100</td><td>4878790</td><td>0.000713775</td><td>0.000713775</td><td>0.000713775</td><td>0.000713775</td><td><b>0.005213775</b></td><td>0.000713775</td></tr>
<tr><td>101</td><td>4919190</td><td>0.000138188</td><td>0.000138188</td><td>0.000138188</td><td>0.000138188</td><td><b>0.000238188</b></td><td>0.000138188</td></tr>
<tr><td>102</td><td>4959600</td><td>0.000164301</td><td>0.000164301</td><td>0.000164301</td><td>0.000164301</td><td>0.000164301</td><td>0.000164301</td></tr>
<tr><td>103</td><td>5000000</td><td>0.000569485</td><td>0.000569485</td><td>0.000569485</td><td>0.000569485</td><td>0.000569485</td><td>0.000569485</td></tr>
</table>

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">ST Frequency (Hz)</th><th colspan="2">ST corner</th><th colspan="2">ST edge</th><th colspan="2">ST bulk</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>4</td><td>1000000</td><td>0.000187057</td><td>0.000187057</td><td>0.000187057</td><td>0.000187057</td><td><b>0.035429348</b></td><td>0.000187057</td></tr>
<tr><td>5</td><td>1040400</td><td>0.000836334</td><td>0.000836334</td><td>0.000836334</td><td>0.000836334</td><td><b>0.132994924</b></td><td>0.000836334</td></tr>
<tr><td>6</td><td>1080810</td><td>0.000835792</td><td>0.000835792</td><td>0.000835792</td><td>0.000835792</td><td><b>0.520659581</b></td><td>0.000835792</td></tr>
<tr><td>7</td><td>1121210</td><td>0.000750196</td><td>0.000750196</td><td>0.000750196</td><td>0.000750196</td><td><b>2.344362530</b></td><td>0.000750196</td></tr>
<tr><td>8</td><td>1161620</td><td>0.000234879</td><td>0.000234879</td><td>0.000234879</td><td>0.000234879</td><td><b>2.202878051</b></td><td>0.000234879</td></tr>
<tr><td>99</td><td>4838380</td><td>0.000480597</td><td>0.000480597</td><td>0.000480597</td><td>0.000480597</td><td>0.000480597</td><td>0.000480597</td></tr>
<tr><td>100</td><td>4878790</td><td>0.000184806</td><td>0.000184806</td><td>0.000184806</td><td>0.000184806</td><td>0.000184806</td><td>0.000184806</td></tr>
<tr><td>101</td><td>4919190</td><td>0.000638671</td><td>0.000638671</td><td>0.000638671</td><td>0.000638671</td><td>0.000638671</td><td>0.000638671</td></tr>
<tr><td>102</td><td>4959600</td><td>0.000523832</td><td>0.000523832</td><td>0.000523832</td><td>0.000523832</td><td>0.000523832</td><td>0.000523832</td></tr>
<tr><td>103</td><td>5000000</td><td>0.000726354</td><td>0.000726354</td><td>0.000726354</td><td>0.000726354</td><td>0.000726354</td><td>0.000726354</td></tr>
</table>


## Supporting observations (`python checks.py`)

1. 338 cells equal their row's draw to 1e-15 mV (SS: 52/57/59, ST: 43/54/73 of 100 for corner/edge/bulk); a chance match per cell is about 2e-12.
2. Rows with corner = edge = bulk to the last digit: 18 SS rows, 22 ST rows; at least two columns equal in 62 SS and 59 ST rows.
3. No cell lies below its row's draw (0 of 600).
4. Nine non-floor cells lie below 0.001 mV (SS corner rows 10, 15, 69; SS edge row 90; SS bulk rows 21, 26, 36, 78, 101); each is a draw plus 0.000255, 0.00051 or 0.0001 mV.
5. The remainders recur: 132 SS non-floor cells hold 78 distinct values and 130 ST cells hold 69; values are shared between corner, edge and bulk columns (e.g. 12 between SS corner and edge). SS bulk remainders in rows 98–101 are 0.0023, 0.023, 0.0045 and 0.0001 mV.
6. Both frequency columns are identical and are 100 points within 4.95 Hz of `linspace(1e6, 5e6, 100)`.
7. The peaks: ST corner 16.7092 mV at 2.85859 MHz, SS corner 0.2720 mV at 2.81818 MHz. The paper gives f0 = 2.77 MHz as the resonance frequency (Fig. 2 text). The Fig. 4c–d curves peak near 16–17 mV and 0.27 mV (by eye), consistent with these cells; floor values (≤ 0.001 mV) are too small to be seen on those axes.
8. The paper reports no means, tests or sample sizes for these cells, so there is no summary to recompute.

## Not explained

- **The 262 non-floor cells.** They equal a draw plus a positive remainder that no generator tested here reproduces. Some remainders recur across rows and columns (check 5); this may mean a smooth curve was sampled and combined with the floor, but I did not establish what the remainder is.
- **Stream positions 0–204.** No cell of the workbook matched them under the same mapping (`scan_sheets.py`, `screen/scan_sheets.txt`).
- **Other sheets.** `Fig. 6(d)` (STT) and `Fig. 6(e)` (SSS), labelled "Experimental voltage distribution ... (mV)", contain 2-decimal values with a similar flat floor (for example 1.12–1.48 mV in most cells of Fig. 6(e)). I did not find a generator for them: a screen of the interior cells of layers 4 and 6 (`screen/screen_fig6e_layers4_6.json`) timed out after 600 s without hits, so it is inconclusive. `Fig. 4(a)`, `4(b)`, `2(a)`, `2(b)` (complex eigenvalues) and `2(c)-(d)` have no value in [0.0001, 0.001). Nothing is claimed for these sheets.
- **Resonance frequency.** The highest corner values (2.82–2.86 MHz) are above the stated 2.77 MHz (about two grid steps of 40.4 kHz); possible detuning, not examined.

## Open checks

- Whether an earlier version (arXiv preprint, thesis) has a Fig. 4c–d table; not looked for.
- Whether the Source Data file is MOESM2 and whether the journal's own Source Data differs.
- What the first 205 draws and the remainders were used for.
- Whether `Fig. 6(d)`/`6(e)` come from the same program under another mapping.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-14).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- NumPy's `RandomState(5489).random_sample` (legacy MT19937, 53-bit doubles from two 32-bit words each) equals MATLAB's default `rand` (verified here against Octave with the saved state `mt19937_seed5489_state.txt`). Positions are counted in doubles, 0-based in Python: SS = `u[205:305]`, ST = `u[305:405]`; in MATLAB `r(206:305)` and `r(306:405)`.
- Rows map to draws in order: sheet row 4 → first draw of the vector, row 103 → last.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2021_26414_MOESM2_ESM.xls [Fig. 4(c)-(d)], column 'bulk' | `np.random.seed(5489)`, then `0.0001 + 0.0009 * np.random.random_sample(279)` | `rng('default')`, then `0.0001 + 0.0009 * rand(279, 1)` | 258–278 | 21 of 21 |
| F1B2 | 41467_2021_26414_MOESM2_ESM.xls [Fig. 4(c)-(d)], column 'edge' | `np.random.seed(5489)`, then `0.0001 + 0.0009 * np.random.random_sample(244)` | `rng('default')`, then `0.0001 + 0.0009 * rand(244, 1)` | 224–243 | 20 of 20 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `Nature-Communications-2021-PMC8664810-10.1038--s41467-021-26414-5-circuit-voltages.csv` | transcription of sheet `Fig. 4(c)-(d)` (100 rows) |
| `replay.py` | regenerates the draws with NumPy, compares all 600 cells, writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave |
| `checks.py` | consistency checks (output saved in `screen/checks_output.txt`) |
| `compare.csv` | published, generated, diff for every cell |
| `transcribe.py`, `scan_sheets.py` | build the CSV and scan all sheets (need `xlrd` and `sources/`) |
| `screen/` | saved outputs: sheet scan, `checks.py`, detector run on Fig. 6(e) cells |
| `sources/` | downloaded spreadsheet, not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "This work was supported by the National key R & D Program of China under Grant No. 2017YFA0303800, the National Natural Science Foundation of China (91850205) and C.H. Lee acknowledges support from Singapore MOE Tier I grant WBS: R-144-000-435-133."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
