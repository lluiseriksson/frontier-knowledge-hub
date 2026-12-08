# Sweep #18187 — Monotile Spin Ice & Pauling Error (`arXiv:2612.06383`, Cycle #1515)

- **Date:** 2026-12-08
- **Paper:** *Exact residual entropy of the monotile artificial spin ice and the sign of Pauling's error*, `arXiv:2612.06383` (`Statistical Mechanics / Aperiodic Tilings & Spin Ice (cond-mat.stat-mech, math-ph)`)
- **Contribution:** [#17015 — `contributions/2026-12-08_monotile_spin_ice_pauling_entropy/NOTE.md`](../contributions/2026-12-08_monotile_spin_ice_pauling_entropy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18217` | **Lemma ID:** `LEM-2026-12-08-333316874`
- **Verification:** **CLEAN PASS** — python -W error verify_monotile_spin_ice_pauling_entropy.py -> CHECKS=129/129, OVERALL: ALL PASS; lean -DwarningAsError=true MonotileSpinIcePaulingEntropy.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `4dd3a1c025238ec1262afadc98c03f310ae0f544ce33125a760b4bd73c8fae9f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Closed corner-counting solution of border-group frequencies n_10 = 1-7f, n_3 = 5f, n_2 = 2f over Q(sqrt(5)) with 9f^2 - 9f + 1 = 0
Exact 16-state verification of Prop 1 (frustrated antihat loop reduces vertices o and n to NAE triangle constraint plus frozen G lock)
Exact Kac-Ward decorated star identity over Q(i/sqrt(3)) and Pauling closed factor 2^{1+3f}(3/4)^{1+f} = (3/2)*6^f
