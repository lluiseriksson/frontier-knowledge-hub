# DP-Bits: Bounding the Influence of Untrusted Data on AI Agent Planners with Priced Guidance: Constructive Lean 4 Universal Priced-Guidance Bit-Budget Composition proving three untrusted planner queries priced at `b1, b2, b3` bits obey additive influence capping `b1 + b2 + b3 <= B` with exact remaining budget `rem = B - (b1 + b2 + b3)`

- **Original Paper:** Nils Lukas, Tameem Bakr, [arXiv:2612.05556](https://arxiv.org/abs/2612.05556)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`04fef546269e7f36`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dp_bits_planner.py`](src/verify_dp_bits_planner.py), [`lean/DpBitsPlanner.lean`](lean/DpBitsPlanner.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nils Lukas, Tameem Bakr ([arXiv:2612.05556](https://arxiv.org/abs/2612.05556), *DP-Bits: Bounding the Influence of Untrusted Data on AI Agent Planners with Priced Guidance*) study DP-Bits: Bounding the Influence of Untrusted Data on AI Agent Planners with Priced Guidance.

## Our Verified Contribution

1. **Universal Priced-Guidance Bit-Budget Composition proving three untrusted planner queries priced at `b1, b2, b3` bits obey additive influence capping `b1 + b2 + b3 <= B` with exact remaining budget `rem = B - (b1 + b2 + b3)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DP-Bits Sequential Untrusted-Guidance Budget Composition) (Python `0/0/0`, `04fef546269e7f36`):** exact-Q/integer verification.
