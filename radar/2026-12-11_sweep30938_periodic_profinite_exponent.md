# Sweep #30938 — Finite exponent for periodic profinite groups (`arXiv:2612.17142`, Cycle #3587)

- **Date:** 2026-12-11
- **Paper:** *Finite exponent for periodic profinite groups*, `arXiv:2612.17142` (`Group Theory (math.GR)`)
- **Contribution:** [#27702 — `contributions/2026-12-11_periodic_profinite_exponent/NOTE.md`](../contributions/2026-12-11_periodic_profinite_exponent/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30398` | **Verifier SHA-256:** `28da7a80b031c4bccddc85d163d6ac1bf8eaeeb3da311f48f4822348b4202b06`
- **Verification:** **CLEAN PASS** — `python -W error verify_periodic_profinite_exponent.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PeriodicProfiniteExponent.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-algebra suites confirming Frobenius norm identities mod p in {2,3,5,7}, E_8 codimension bounds >= 248, and 3x3 sandwich relations
- Formalized 20 Init-only Lean 4.36.0 theorems including norm_poly_telescoping, simple_lie_e8_bound_below_247, and support_subset_twice_codim (ALL_ZERO_BAD)
