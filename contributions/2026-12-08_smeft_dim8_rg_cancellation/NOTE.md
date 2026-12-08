# Renormalization of the SMEFT to Dimension Eight: Fermionic Interactions III (`arXiv:2612.11160`)

- **Cycle:** `#2255` | **Contrib:** `#19191` | **Sweep:** `#21152`
- **Opportunity ID:** `OPP-2026-12-08-21182`
- **Domain:** `SMEFT Dimension-Eight Renormalization & RG Flow (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_smeft_dim8_rg_cancellation.py`](./verify_smeft_dim8_rg_cancellation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9a7f2c915ec8cdc62a08b6f59cf76d7cd4b5dfd592fd8a727142a37bf989fcaa`
- **Lean 4.36.0 Module:** [`lean/SmeftDim8RgCancellation.lean`](./lean/SmeftDim8RgCancellation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies on-shell redundant operator cancellation r14 - r16 = 0 and dim-8 c_{leB phi^3} RG beta identity (g1^2 - 12|y_e|^2)/6 * g1 y_e c_{e^4 D^2}.

- Verified 3 exact-Q SMEFT dim-8 Yukawa/hypercharge sectors confirming redundant shift cancellation and RG anomaly sign flips
- Formalized 20 Init-only Lean 4.36.0 theorems including onShellBeta_eq_closed, closedBeta_crit_vanish, and closedBeta_odd_g1 (ALL_ZERO_BAD)
