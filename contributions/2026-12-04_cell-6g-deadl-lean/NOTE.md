# Dynamic Cell Sizing Beyond Load: Deadline Pressure for Heterogeneous 6G Traffic: Constructive Lean 4 Universal URLLC Deadline-Satisfaction Conservation proving on-time plus expired packets `nOk + nExp = nPkt` enforce `nOk <= nPkt ∧ nPkt - nOk = nExp`

- **Original Paper:** Sneihil Gopal, Webert Montlouis, [arXiv:2612.04586](https://arxiv.org/abs/2612.04586)
- **Date (UTC):** 2026-12-04T18:58:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`adf440b02a42cf2b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cell_6g_deadl.py`](src/verify_cell_6g_deadl.py), [`lean/Cell6gDeadl.lean`](lean/Cell6gDeadl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sneihil Gopal, Webert Montlouis ([arXiv:2612.04586](https://arxiv.org/abs/2612.04586), *Dynamic Cell Sizing Beyond Load: Deadline Pressure for Heterogeneous 6G Traffic*) study Dynamic Cell Sizing Beyond Load: Deadline Pressure for Heterogeneous 6G Traffic.

## Our Verified Contribution

1. **Universal URLLC Deadline-Satisfaction Conservation proving on-time plus expired packets `nOk + nExp = nPkt` enforce `nOk <= nPkt ∧ nPkt - nOk = nExp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (6G Heterogeneous-Traffic Deadline-Pressure Delivery Conservation) (Python `0/0/0`, `adf440b02a42cf2b`):** exact-Q/integer verification.
