# Sweep #26724 — Separating Quantum Models in the Synchronous Tsirelson Problem (`arXiv:2612.09484`, Cycle #2933)

- **Date:** 2026-12-10
- **Paper:** *Separating Quantum Models in the Synchronous Tsirelson Problem*, `arXiv:2612.09484` (`Operator Algebras & Quantum Information (math.OA; quant-ph)`)
- **Contribution:** [#24078 — `contributions/2026-12-10_synchronous_tsirelson_models/NOTE.md`](../contributions/2026-12-10_synchronous_tsirelson_models/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26629` | **Verifier SHA-256:** `47640f538c3ba1835aa05109d243747d110d9d14e8c6cf01a247420b70b779bb`
- **Verification:** **CLEAN PASS** — `python -W error verify_synchronous_tsirelson.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SynchronousTsirelsonModels.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q projection suites covering D_fin(4) binary tables, M_4(Q) clock-pair trace norms, and linear correlation functional mixing
- Formalized 20 Init-only Lean 4.36.0 theorems including binary_table_sum_one, binary_table_entry00_nonneg, and four_lt_eight_separation (ALL_ZERO_BAD)
