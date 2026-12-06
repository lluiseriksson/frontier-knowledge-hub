# Sweep #13879 — Schlichting (arXiv:2503.14288): Symmetric vs Genuine Symmetric Hermitian K-Theory (`arXiv:2503.14288`, Cycle #1212)

- **Date:** 2026-12-06
- **Paper:** *Symmetric versus genuine symmetric forms in Hermitian $K$-theory*, `arXiv:2503.14288` (`math.KT`)
- **Contribution:** [#12966 — `contributions/2026-12-06_schlichting_symmetric_genuine_hermitian_k_theory/NOTE.md`](../contributions/2026-12-06_schlichting_symmetric_genuine_hermitian_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13909` | **Lemma ID:** `LEM-2026-12-06-333316571`
- **Verification:** **CLEAN PASS** — verify_schlichting_symmetric_genuine_hermitian_k_theory.py PASS 412/412 + SchlichtingGenuineHermitianK.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `b4e1152434e07c28191e5f4cb0d5051ca0671bee8e65b794a95ddab740ed5776`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked full MainGW vs MainL comparison threshold alignment and 2-NZD one-degree improvements across -4 <= r <= 5 and -8 <= n <= 9.
Verified L^s_n(Z) 4-periodicity and finite-field Witt ring exponent dichotomy (2 for p == 1 mod 4 vs 4 for p == 3 mod 4) across odd primes < 100.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving GW/L threshold covariance, Bott 2-shift covariance, KSp n >= 0 comparison range, and 4-periodicity.
