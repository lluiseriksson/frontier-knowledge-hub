# Cycle #2101 — Grounded Text-to-SQL Execution Implication & Unfaithfulness Rate Bounds (`arXiv:2612.11688`)

- **Paper:** Arjun Rao, Nishant Gopinath, *Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL*, [`arXiv:2612.11688`](https://arxiv.org/abs/2612.11688) (`cs.IR`, `cs.AI`, `cs.DB`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_grounded_sql_unfaithfulness_gap.py`](./verify_grounded_sql_unfaithfulness_gap.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/GroundedSqlUnfaithfulnessGap.lean`](./lean/GroundedSqlUnfaithfulnessGap.lean)

## Verified Core Results
1. **Grounded Data-Match Implication & Unfaithfulness Rate (`main.tex`):** Exact rational checks on `GDM(c) <= dm(c)`, pointwise unfaithfulness `dm(c_i) - GDM(c_i) in {0, 1}`, and aggregate unfaithfulness fraction `U = (1/N) sum [dm(c_i) - GDM(c_i)] in [0, mean(dm)] <= 1`.
