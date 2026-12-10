# Sweep #26252 — Clear Rings, Unit-Regular Stable Range One, and Peirce--Schur Decompositions (`arXiv:2612.09557`, Cycle #2906)

- **Date:** 2026-12-10
- **Paper:** *Clear Rings, Unit-Regular Stable Range One, and Peirce--Schur Decompositions*, `arXiv:2612.09557` (`Noncommutative Rings & Algebras (math.RA)`)
- **Contribution:** [#23671 — `contributions/2026-12-10_clear_rings_peirce_schur/NOTE.md`](../contributions/2026-12-10_clear_rings_peirce_schur/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26157` | **Verifier SHA-256:** `125a5570994b048c47a307d72748240e1bf71dd68df1e22dd9011a6b4fa1a496`
- **Verification:** **CLEAN PASS** — `python -W error verify_clear_rings_peirce.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ClearRingsPeirceSchur.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact finite-ring & matrix suites confirming 100% clear/2-good coverage on M_2(F_p) and ursr = 1 on Z/6Z, Z/10Z, Z/12Z
- Formalized 20 Init-only Lean 4.36.0 theorems including peirce_complement_idempotent, schur_complement_det_factor, and ursr_symm_swap_identity (ALL_ZERO_BAD)
