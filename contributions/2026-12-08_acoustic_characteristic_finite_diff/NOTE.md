# Programmatic Discovery of Physical Dynamics (`arXiv:2612.11280`)

- **Cycle:** `#2198` | **Contrib:** `#18864` | **Sweep:** `#20650`
- **Opportunity ID:** `OPP-2026-12-08-20680`
- **Domain:** `Programmatic Physics & Acoustic Stencil Operators (cs.AI, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_acoustic_characteristic_finite_diff.py`](./verify_acoustic_characteristic_finite_diff.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6ed7616378b7efd58dba74d7715ba4bc6468a8842bf96f2fe2c374cdb9ec9d13`
- **Lean 4.36.0 Module:** [`lean/AcousticCharacteristicFiniteDiff.lean`](./lean/AcousticCharacteristicFiniteDiff.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies centered difference linear exactness (P_{i+1} - P_{i-1}) = 2 dx * s, telescoping sums, and Riemann invariant decoupling.

- Verified 3 exact-Q acoustic staggered-grid fields confirming centered gradient exactness and Riemann characteristic recovery
- Formalized 20 Init-only Lean 4.36.0 theorems including centeredDiff2_linear_exact, centeredDiff2_even_sum, and centeredDiff2_antisymm (ALL_ZERO_BAD)
