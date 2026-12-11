# Sweep #30884 — The source of the Riemann xi-function (`arXiv:2612.17242`, Cycle #3533)

- **Date:** 2026-12-11
- **Paper:** *The source of the Riemann xi-function*, `arXiv:2612.17242` (`Number Theory (math.NT); Functional Analysis (math.FA)`)
- **Contribution:** [#27648 — `contributions/2026-12-11_riemann_xi_source_de_branges/NOTE.md`](../contributions/2026-12-11_riemann_xi_source_de_branges/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30344` | **Verifier SHA-256:** `b75db7f05ae9d79a1a19a33b60294d14c668fcc441e48c08f72c44ed1f9560f9`
- **Verification:** **CLEAN PASS** — `python -W error verify_riemann_xi_source_de_branges.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RiemannXiSourceDeBranges.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q de-Branges suites confirming symplectic generator J & H(a), SL(2) transfer invariance of reproducing pairing, and Hermite-Biehler growth
- Formalized 20 Init-only Lean 4.36.0 theorems including symplectic_bilinear_sl2_invariance, hb_hermite_biehler_slice, and hamiltonian_diag_det_one (ALL_ZERO_BAD)
