# Strategic Merging of Project Proposals in Participatory Budgeting (`arXiv:2612.10872`)

- **Cycle:** `#2376` | **Contrib:** `#20112` | **Sweep:** `#22163`
- **Opportunity ID:** `OPP-2026-12-09-22193`
- **Domain:** `Participatory Budgeting Strategic Merging, Phragmen & MES (cs.GT)`
- **Python Verifier (`-W error`):** [`verify_pb_phragmen_merge_mediant.py`](./verify_pb_phragmen_merge_mediant.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6b5ad9dda08bcf4fc8971ee1abf60fc1310fcdb9f6db9d02df2a90ffbe6efebd`
- **Lean 4.36.0 Module:** [`lean/PbPhragmenMergeMediant.lean`](./lean/PbPhragmenMergeMediant.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Phragmen merged net-cost-per-supporter mediant enclosure r1 <= (rem1+rem2)/(s1+s2) <= r2 and Equal-Shares endowment cap bounds.

- Verified 3 exact-Q Phragmen mediant merging, Method of Equal Shares endowment cap, and budget shortfall impossibility checks
- Formalized 20 Init-only Lean 4.36.0 theorems including phragmen_merge_left, mediant_enclosure, and capShare_idempotent (ALL_ZERO_BAD)
