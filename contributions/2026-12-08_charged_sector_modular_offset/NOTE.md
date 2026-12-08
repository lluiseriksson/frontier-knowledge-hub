# On charged sectors and entropy in QFT (`arXiv:2612.11352`)

- **Cycle:** `#2170` | **Contrib:** `#18836` | **Sweep:** `#20622`
- **Opportunity ID:** `OPP-2026-12-08-20652`
- **Domain:** `Algebraic QFT Modular Entropy & Charged Sectors (hep-th, math-ph, math.OA)`
- **Python Verifier (`-W error`):** [`verify_charged_sector_modular_offset.py`](./verify_charged_sector_modular_offset.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=be78350b3eccbeb9ae268a7875b44db5af4f2d4cadcc4d0bd8dd9911d0746349`
- **Lean 4.36.0 Module:** [`lean/ChargedSectorModularOffset.lean`](./lean/ChargedSectorModularOffset.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies conjugate charged-sector modular Hamiltonian reflection K_rho + K_conj = 0 and Wheeler-DeWitt clock-system constraint H_C + H_S = 0.

- Verified 3 exact-Q charged-sector modular offset combinations confirming reflection conjugation and composite constraint vanishing
- Formalized 20 Init-only Lean 4.36.0 theorems including modBetaK_sum_conj, conjNeg_invol, and wdwSum_add (ALL_ZERO_BAD)
