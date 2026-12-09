# Performance and Security Analysis of Noise-Aware Sequential Quantum Secret Sharing Using Single-Qudit Systems (`arXiv:2612.10861`)

- **Cycle:** `#2383` | **Contrib:** `#20119` | **Sweep:** `#22170`
- **Opportunity ID:** `OPP-2026-12-09-22200`
- **Domain:** `Single-Qudit Sequential Quantum Secret Sharing & Depolarizing Channels (quant-ph, cs.CR)`
- **Python Verifier (`-W error`):** [`verify_qudit_depolarizing_secret_sharing.py`](./verify_qudit_depolarizing_secret_sharing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b1926d478d9415a03b60a2e29a720e9c4e1823eabda8eca81adb9296c6aa92ea`
- **Lean 4.36.0 Module:** [`lean/QuditDepolarizingSecretSharing.lean`](./lean/QuditDepolarizingSecretSharing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sequential qudit depolarizing contraction q*x + (1-q)*invD minimax envelope, retain-weight decay, and modular Z_d valid-outcome invariance.

- Verified 3 exact-Q sequential depolarizing trajectory, modular Z_d outcome fraction 1/d, and linear secret reconstruction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mixStep_ge_min, mixStep_le_max, and mixStep_mono_invD (ALL_ZERO_BAD)
