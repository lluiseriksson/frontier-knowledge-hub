# Sweep #12940 — Charlton-Radchenko-Rudenko (arXiv:2505.02202): Multiple Polylogarithms & Steinberg Module (`arXiv:2505.02202`, Cycle #1163)

- **Date:** 2026-12-06
- **Paper:** *Multiple polylogarithms and the Steinberg module*, `arXiv:2505.02202` (`math.NT`)
- **Contribution:** [#12077 — `contributions/2026-12-06_charlton_radchenko_rudenko_polylogs_steinberg/NOTE.md`](../contributions/2026-12-06_charlton_radchenko_rudenko_polylogs_steinberg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12970` | **Lemma ID:** `LEM-2026-12-06-333316522`
- **Verification:** **CLEAN PASS** — verify_charlton_radchenko_rudenko_polylogs_steinberg.py PASS 174/174 + CharltonRadchenkoRudenkoPolylogs.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `3b8278bf0330d175fc8b991e026b41810815a02afc3bdb451a3da553a1aa5634`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified identically over Q[[s1, s2]] across 147 monomial terms (3 parameter tuples) that the Galois-invariant Li_{2,2}(x1,x2) reduction equals its 9-term Li_{3,1}/Li_4 expression.
Checked 3-dimensional Steinberg 4-vector alternating Plucker identities and exact dimension match C(n-1, d-1) = dim Sym^{n-d}(Q^d).
Formalized 20 constructive Lean 4.36.0 theorems proving Steinberg skew-symmetry, 3-term Plucker vanishing, canonical weight-depth conservation, and Sym^{n-d} degree bounds.
