# Sweep #30346 — Distinguished self-dual representations of metaplectic GL(2) (`arXiv:2612.15399`, Cycle #3440)

- **Date:** 2026-12-11
- **Paper:** *Distinguished self-dual representations of metaplectic GL(2)*, `arXiv:2612.15399` (`Representation Theory (math.RT)`)
- **Contribution:** [#27195 — `contributions/2026-12-11_metaplectic_gl2_orthogonal/NOTE.md`](../contributions/2026-12-11_metaplectic_gl2_orthogonal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30251` | **Verifier SHA-256:** `ace21122ff320193a36c2c193d517d2bbea18f124be471ded19fd3615ef1c3ec`
- **Verification:** **CLEAN PASS** — `python -W error verify_metaplectic_gl2_orthogonal.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MetaplecticGl2Orthogonal.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q metaplectic-representation suites confirming Legendre(-1, p) == +1 on p == 1 mod 4, symmetric bilinear invariance & sigma^2 = id, and -x^2 squareness on F_5
- Formalized 20 Init-only Lean 4.36.0 theorems including frobenius_schur_sq_one, symplectic_form_alternating, and dualizing_involution_order_two (ALL_ZERO_BAD)
