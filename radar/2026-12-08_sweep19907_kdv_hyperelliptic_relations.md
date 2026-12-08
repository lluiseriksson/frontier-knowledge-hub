# Sweep #19907 — Korteweg-de Vries relations in the field of hyperelliptic functions (`arXiv:2612.11174`, Cycle #1900)

- **Date:** 2026-12-08
- **Paper:** *Korteweg-de Vries relations in the field of hyperelliptic functions*, `arXiv:2612.11174` (`Integrable Systems & Hyperelliptic Geometry (math.CV)`)
- **Contribution:** [#18411 — `contributions/2026-12-08_kdv_hyperelliptic_relations/NOTE.md`](../contributions/2026-12-08_kdv_hyperelliptic_relations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19937` | **Verifier SHA-256:** `29c56687b61b38931723220746ba5203a9de4ed64f570c80957e75904b56591a`
- **Verification:** **CLEAN PASS** — `python -W error verify_kdv_hyperelliptic_relations.py` -> `CHECKS=1610`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KdvHyperellipticRelations.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 1,610 exact rational degenerate Weierstrass KdV soliton limit evaluations u_xxx = 6 u u_x, odd-index grade conservation across g=1..7, and bilinear pair telescoping
- Formalized 20 Init-only Lean 4.36.0 theorems for homogeneous grade invariance (1+1+(2s-1))+(1+(j+k-2s-1)) = 1+j+k, odd parity preservation, and soliton coefficients (ALL_ZERO_BAD)
