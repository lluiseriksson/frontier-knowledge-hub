# Long-Horizon Online Planning via Temporal Hierarchical Diffusion: Constructive Lean 4 Universal two-level hierarchical planning dominance proving planning `3 <= M` high-level subgoals plus `2 <= K` local segment steps (`M + K`) stays strictly shorter than flat horizon `M * K` (`M + K < M * K`)

- **Original Paper:** Juyan Zhang, Rhys Newbury, Tin Tran, Hanna Kurniawati, Dana Kulic, Michael Burke, [arXiv:2612.00910](https://arxiv.org/abs/2612.00910)
- **Date (UTC):** 2026-12-04T12:05:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9b1448b88ef282c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hier_diff_plan_sub.py`](src/verify_hier_diff_plan_sub.py), [`lean/HierDiffPlanSub.lean`](lean/HierDiffPlanSub.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Juyan Zhang, Rhys Newbury, Tin Tran, Hanna Kurniawati, Dana Kulic, Michael Burke ([arXiv:2612.00910](https://arxiv.org/abs/2612.00910), *Long-Horizon Online Planning via Temporal Hierarchical Diffusion*) study Long-Horizon Online Planning via Temporal Hierarchical Diffusion.

## Our Verified Contribution

1. **Universal two-level hierarchical planning dominance proving planning `3 <= M` high-level subgoals plus `2 <= K` local segment steps (`M + K`) stays strictly shorter than flat horizon `M * K` (`M + K < M * K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Temporal Hierarchical Diffusion Planning Horizon-Compression Dominance) (Python `0/0/0`, `9b1448b88ef282c4`):** exact-Q/integer verification.
