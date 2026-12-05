# Sweep #6496 — Rankin-Selberg L-Function Twisted Second Moment & Non-Vanishing in Short Weight Intervals (`arXiv:2611.41521`, Cycle #464)

- **Date:** 2026-12-05
- **Paper:** *Second moments and non-vanishing of Rankin--Selberg L-functions in the weight aspect*, `arXiv:2611.41521` (`math.NT`)
- **Contribution:** [#6283 — `contributions/2026-12-05_rankin_selberg_nonvanishing/NOTE.md`](../contributions/2026-12-05_rankin_selberg_nonvanishing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6521` | **Lemma ID:** `LEM-2026-12-05-333315824`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `2459de8aa7415cd4d6609f563d559a7adfd100a3930693a647c0adbebc447741`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Confirmed Kim-Sarnak theta=7/64 spectral bridge yields crossover delta=79/87, rho_cap=50/87, a_cap=25/174, and exact rational non-vanishing bounds 0.048378 (delta=2/5), 0.327980 (delta=9/10), and 0.331519 (delta>=79/87).
Verified exact variational optimality of mollifier polynomial P_a(u) = (3(a+1)u^2 - au^3)/(3+2a) attaining mu_1^2/mu_2 = 1 - (1+a)^{-3} across 5 a-values and 25 polynomial perturbations.
Checked 100 rational Chebyshev Hecke identities, Eq. (1134) generating-series match to degree 10, and Eq. (3976) partial-summation positivity Q_Y(f) >= 0 across 20 zero-axiom Lean 4.36.0 theorems.
