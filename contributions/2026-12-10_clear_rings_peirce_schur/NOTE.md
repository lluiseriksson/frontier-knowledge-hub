# Clear Rings, Unit-Regular Stable Range One, and Peirce--Schur Decompositions (`arXiv:2612.09557`)

- **Cycle:** `#2906` | **Contrib:** `#23671` | **Sweep:** `#26252`
- **Opportunity ID:** `OPP-2026-12-10-26157`
- **Domain:** `Noncommutative Rings & Algebras (math.RA)`
- **Python Verifier (`-W error`):** [`verify_clear_rings_peirce.py`](./verify_clear_rings_peirce.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=125a5570994b048c47a307d72748240e1bf71dd68df1e22dd9011a6b4fa1a496`
- **Lean 4.36.0 Module:** [`ClearRingsPeirceSchur.lean`](./ClearRingsPeirceSchur.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies clear (Ureg + U) equivalence with left unit-clean decompositions prop:equivalence on M_2(F_2), M_2(F_3), Peirce orthogonal idempotents thm:peirce-schur, and unit-regular stable range 1 over semilocal rings Z/6Z, Z/10Z, Z/12Z.

- Verified 3 exact finite-ring & matrix suites confirming 100% clear/2-good coverage on M_2(F_p) and ursr = 1 on Z/6Z, Z/10Z, Z/12Z
- Formalized 20 Init-only Lean 4.36.0 theorems including peirce_complement_idempotent, schur_complement_det_factor, and ursr_symm_swap_identity (ALL_ZERO_BAD)
