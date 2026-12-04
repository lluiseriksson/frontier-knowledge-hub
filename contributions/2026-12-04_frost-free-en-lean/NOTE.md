# FROST: A Free-Energy Framework for Reducing Capability Transfer Under Black-Box Querying: Constructive Lean 4 Universal Capability-Transfer Suppression Bound proving positive suppression `drop >= 1` with `tFrost + drop = tRaw` implies `tFrost < tRaw`

- **Original Paper:** Tanmay Shailesh Joshi, Anusa Saha, Raxit Goswami, Vinija Jain, Aman Chadha, Amitava Das, [arXiv:2612.00282](https://arxiv.org/abs/2612.00282)
- **Date (UTC):** 2026-12-04T12:06:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d227febe1a388147`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frost_free_en.py`](src/verify_frost_free_en.py), [`lean/FrostFreeEn.lean`](lean/FrostFreeEn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tanmay Shailesh Joshi, Anusa Saha, Raxit Goswami, Vinija Jain, Aman Chadha, Amitava Das ([arXiv:2612.00282](https://arxiv.org/abs/2612.00282), *FROST: A Free-Energy Framework for Reducing Capability Transfer Under Black-Box Querying*) study FROST: A Free-Energy Framework for Reducing Capability Transfer Under Black-Box Querying.

## Our Verified Contribution

1. **Universal Capability-Transfer Suppression Bound proving positive suppression `drop >= 1` with `tFrost + drop = tRaw` implies `tFrost < tRaw` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FROST Free-Energy Black-Box Transfer Suppression Bound) (Python `0/0/0`, `d227febe1a388147`):** exact-Q/integer verification.
