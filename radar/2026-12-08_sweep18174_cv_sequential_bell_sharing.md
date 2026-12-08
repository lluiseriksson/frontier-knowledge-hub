# Sweep #18174 — CV Sequential Bell Sharing (`arXiv:2612.08605`, Cycle #1502)

- **Date:** 2026-12-08
- **Paper:** *Sequential sharing of Bell nonlocality in continuous-variable systems*, `arXiv:2612.08605` (`Quantum Information / CV Bell Nonlocality (quant-ph)`)
- **Contribution:** [#17002 — `contributions/2026-12-08_cv_sequential_bell_sharing/NOTE.md`](../contributions/2026-12-08_cv_sequential_bell_sharing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18204` | **Lemma ID:** `LEM-2026-12-08-333316861`
- **Verification:** **CLEAN PASS** — python -W error verify_cv_sequential_bell_sharing.py -> CHECKS=102/102, OVERALL: ALL PASS; lean -DwarningAsError=true CvSequentialBellSharing.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `3a99967acc0c6174fc5cfce0c56c059c5e44d7efe2e0ffebd3eae164f532e954`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Pythagorean rational parametrization of unsharp sharpness recursion eta_k(phi) giving 0 < eta_1 < eta_2 < 1 with strict CHSH > 2 violation
Cauchy-Schwarz upper envelope I_N <= 2*sqrt(u1 + 4^{1-N}*u2) for arbitrary pseudospin singular values
Exact cleared-denominator finite chain depth cap 4^{N-1}*(1 - u1) < u2 whenever longitudinal correlation u1 < 1
