# environment-aware-pid

Code, result files and figures for the manuscript "Learning-Based Commissioning of Environment-Aware
Proportional–Integral–Derivative Controllers via Staged Training and Adversarial Validation"
(under review).

This repository contains the simulation code, the result files of every experiment reported in the
manuscript, the figures, and the scripts that compute the summary statistics and tables from those
result files. The manuscript text is not part of the repository while the paper is under review.

All results are from simulation. No physical experiment is included.

## Note on language

The code was written in Turkish: file names, identifiers, comments and log messages are Turkish and
were left unchanged, so that the code in this repository is the code that produced the results. The
glossary at the end of this file gives the terms needed to read it.

## Contents

| Folder | Content |
|---|---|
| `kod/` | Simulation core, case definitions, experiment scripts, statistics, figure and table scripts |
| `kod/temel/` | Code of the originally submitted manuscript, kept as the regression reference, and the soft actor-critic searcher |
| `sonuc/` | Result files (`E*.json`), summary files (`OZET_*.json`, `OZET_*.md`) and run logs (`*.log`) |
| `sekil/` | Figures of the manuscript (300 dpi PNG) |
| `makale/` | Output folder of `kod/tablo.py` (parameter table) |

The summary files `sonuc/OZET_*.json` hold every number reported in the manuscript and its
supplementary tables; `sonuc/OZET_*.md` give the same summaries as tables.

## Requirements

Python 3.13 with the packages in `requirements.txt` (versions used for the reported results:
numpy 2.1.3, numba 0.61.0, scipy 1.15.3, matplotlib 3.10.6, torch 2.6.0). PyTorch is needed only
for the soft actor-critic searcher in `deney_karsit.py`.

Random seeds are fixed inside the scripts. Results were produced on Windows 11; small numerical
differences on other platforms or library versions cannot be excluded.

## Code

| File | Role |
|---|---|
| `kod/cekirdek.py` | Simulation core: plants, PID loop, correction structures (linear, exponential, saturating, quadratic), cost, safety monitoring, SPSA and PSO training stages |
| `kod/vakalar.py` | The four cases: diesel governor, heater, motor, continuous stirred-tank reactor; the two protocols |
| `kod/deney_ana.py` | E1: main experiment, ten seeds, all controllers, training and envelope evaluation |
| `kod/deney_dayaniklilik.py` | E2: measurement noise, load disturbance, environment changing within a run, error in the environment measurement |
| `kod/deney_duyarlilik.py` | E3: sensitivity to cost weights, normalisation and the worst-case weight λ |
| `kod/deney_yapi.py` | E4: correction structure, number of training conditions, optimiser, budget, coefficient bounds |
| `kod/deney_karsit.py` | E5: adversarial envelope search at equal budget: Sobol sequence, random search, differential evolution, soft actor-critic |
| `kod/deney_guvenlik.py` | E6: number of unsafe experiments during training, with and without the monitoring layer |
| `kod/deney_guvenlik_spsa.py` | E6b: the same count for stage two started from the SPSA parent (needs the E1 results; writes `sonuc/E6b_guvenlik_spsa_<case>.json`, which `ozet_ek.py` merges into `OZET_E6.json`) |
| `kod/deney_kararlilik.py` | E7: stability margins of the trained loops |
| `kod/deney_ince.py` | E8: refinement of the base gains after the second stage |
| `kod/deney_isitici_ideal.py` | E9: heater, comparison with the ideal gain schedule |
| `kod/istatistik_ana.py` | Paired statistics of E1, writes `sonuc/OZET_E1*.json` |
| `kod/ozet_ek.py` | Summaries of E2 to E8, writes `sonuc/OZET_E2.json` to `OZET_E8.json` |
| `kod/tablo.py` | Parameter table, writes `makale/tablo_parametre.md` and `sonuc/OZET_TABLO.json` |
| `kod/sekil.py` | All figures, writes `sekil/*.png` |
| `kod/sinama_regresyon.py` | Check that `cekirdek.py` reproduces the numbers of the submitted code (`kod/temel/rapor/gereklilik.json`) |
| `kod/sinama_duman.py` | Small-budget smoke test of the calls used by E2 to E5 |
| `kod/temel/makale_sim.py`, `vaka.py`, `vaka_genis.py`, `deney_gereklilik.py` | Simulation code of the submitted manuscript and the script that produced the regression reference |
| `kod/temel/rakip/sac_rakip.py` | Soft actor-critic searcher |

## Protocols and file tags

Two protocols are used. In the *plain* protocol (`gonderilen`, no tag in file names) training runs
without the safety monitoring layer, as in the submitted simulations. In the *monitored* protocol
(`izlemeli`, tag `i`, for example `E1i_ana_dizel.json`) the monitoring layer is active. The main
results of the revised manuscript are from the monitored protocol.

## Reproducing the results

Run from the `kod/` folder. `run_all.sh` runs every step in the order used for the manuscript,
one after another. The individual steps are:

```
python deney_ana.py <case> <protocol>            # case: dizel | isitici | motor | cstr ; protocol: gonderilen | izlemeli
python istatistik_ana.py                         # plain protocol
python istatistik_ana.py i                       # monitored protocol
python deney_kararlilik.py <case> <protocol>     # dizel, isitici, motor
python deney_guvenlik.py <case>
python deney_guvenlik_spsa.py <case>
python deney_dayaniklilik.py <case> izlemeli
python deney_duyarlilik.py <case> izlemeli
python deney_ince.py <case> izlemeli
python deney_isitici_ideal.py izlemeli
python deney_yapi.py dizel izlemeli
EAAI_HAFIF=1 python deney_yapi.py isitici izlemeli
EAAI_HAFIF=1 python deney_yapi.py cstr izlemeli
python deney_karsit.py dizel izlemeli
python deney_karsit.py cstr izlemeli
python deney_karsit.py dizel gonderilen
python ozet_ek.py
python tablo.py
python sekil.py
```

`deney_ana.py` must be run first for a case and protocol; the other experiments read its result
file. With `EAAI_HAFIF=1` the structure experiment skips the training of the nonlinear structures
on 16 and 64 conditions; the heater and reactor results in the manuscript were produced with this
reduced scope, the governor results with the full scope.

The structure and adversarial-search experiments are the long ones (several hours each on a
desktop computer). The remaining steps, the statistics, tables and figures take minutes.

## Agreement with the code of the submitted manuscript

`kod/sinama_regresyon.py` compares `cekirdek.py` (plain protocol) with the reference numbers of
the submitted code, ten seeds, three cases; its output is in `sonuc/gunluk_regresyon.log`.

- A single closed-loop evaluation agrees to rounding (differences below 1e-13).
- Results trained with particle swarm optimisation agree to rounding, with one exception: one
  governor seed of the second stage differs by 7.5e-3 in cost (0.12%), because that stage runs SPSA.
- Results trained with SPSA do not agree to rounding. The largest differences in cost are 9.2e-2
  (1.4%) for the governor and 2.0e-1 for the motor; the heater agrees to 2e-9. The script therefore
  prints `FARK VAR` (difference found) against its 1e-9 threshold.

The SPSA differences come from the sensitivity of the SPSA recursion to rounding, not from a
difference in the algorithm: the cost contains the settling time, which is discontinuous in the
gains, and the two code bases order floating-point operations differently. Perturbing the starting
gains of `cekirdek.py` itself by a relative 1e-13 changes the SPSA results by the same amounts
(motor first stage up to 0.53 in cost, governor second stage up to 2.2e-2). All numbers in the
revised manuscript come from `cekirdek.py`.

## Glossary

| Turkish | English |
|---|---|
| vaka | case |
| dizel, isitici, motor, cstr | diesel governor, heater, motor, reactor |
| gonderilen, izlemeli | plain protocol (as submitted), monitored protocol |
| tohum | seed |
| asama1, asama2 | first stage (base gains), second stage (correction coefficients) |
| egitim, zarf | training conditions, envelope (full range of environment conditions) |
| kosul | condition |
| yapi: lin, us, tanh, kare | structure: linear, exponential, saturating, quadratic |
| karsit | adversarial search |
| dayaniklilik | robustness |
| duyarlilik | sensitivity |
| guvenlik, guvensiz | safety, unsafe |
| kararlilik | stability |
| ince | refinement |
| ozet | summary |
| sonuc | result |
| sekil, tablo | figure, table |
| gunluk | log |
| esli | paired |
| ort, medyan | mean, median |
| oran, pay | ratio, share |
| ceza | penalty |
| butce | budget |
| satirlar | rows |
| sinama | test |
| derle, kaynak, cikti | build, source, output |
