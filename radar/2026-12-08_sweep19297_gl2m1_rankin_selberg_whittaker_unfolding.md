# Sweep #19297 — Odd-Rank GL(2m+1) Checkerboard Unipotent Unfolding & Three-Factor Euler Products (`arXiv:2612.10482`, Cycle #1735)

- **Date:** 2026-12-08
- **Paper:** *Multivariable Rankin-Selberg Integrals on GL(2m+1)*, `arXiv:2612.10482` (`Automorphic Forms, L-Functions & Rankin-Selberg Integrals (math.NT, math.RT)`)
- **Contribution:** [#17906 — `contributions/2026-12-08_gl2m1_rankin_selberg_whittaker_unfolding/NOTE.md`](../contributions/2026-12-08_gl2m1_rankin_selberg_whittaker_unfolding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19327` | **Lemma ID:** `LEM-2026-12-08-333317094`
- **Verification:** **CLEAN PASS** — python -W error verify_gl2m1_rankin_selberg_whittaker_unfolding.py -> CHECKS=23/23, OVERALL: ALL PASS; lean -DwarningAsError=true Gl2m1RankinSelbergWhittakerUnfolding.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `a7392d9b65fbd40fa9ff675398e0c5185f28b394acb35c819af0a96e59746df7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified matrix multiplicative closure of checkerboard unipotent N_1 and parabolic subgroup P^0_{2m,1} (n_{i,j}=0 unless i == j mod 2) across GL(3), GL(5), and GL(7)
Verified upper-triangular unipotent Whittaker additive character homomorphism psi_N(u1 u2) = psi_N(u1) + psi_N(u2) and non-open double-coset unipotent N_{2m+1-r, r} cuspidal collapse
Formalized GL(2m+1) parabolic partitions, checkerboard transitivity, unipotent superdiagonal multiplication, and positive-block dimension bounds across 20 Lean 4.36.0 theorems
