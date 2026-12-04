# SemMV: Materialized Views for Semantic Query Processing over Evolving Data: Constructive Lean 4 Universal Incremental-View Maintenance Savings proving reusing `nCache >= 1` unchanged materialized semantic rows (`nDelta + nCache = nTot`) strictly cuts per-update LLM invocation cost `nDelta * cLlm < nTot * cLlm` for `cLlm >= 1`

- **Original Paper:** Wanting Li (1), Hengze Lu (1), Zixin Wei (1), Shanghao Liu (1), Yongjun He (2), Wenqi Jiang (1) ((1) National University of Singapore, (2) ETH Zurich), [arXiv:2612.05260](https://arxiv.org/abs/2612.05260)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c1ac6fcd6e4eb2e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_semmv_mat_view.py`](src/verify_semmv_mat_view.py), [`lean/SemmvMatView.lean`](lean/SemmvMatView.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wanting Li (1), Hengze Lu (1), Zixin Wei (1), Shanghao Liu (1), Yongjun He (2), Wenqi Jiang (1) ((1) National University of Singapore, (2) ETH Zurich) ([arXiv:2612.05260](https://arxiv.org/abs/2612.05260), *SemMV: Materialized Views for Semantic Query Processing over Evolving Data*) study SemMV: Materialized Views for Semantic Query Processing over Evolving Data.

## Our Verified Contribution

1. **Universal Incremental-View Maintenance Savings proving reusing `nCache >= 1` unchanged materialized semantic rows (`nDelta + nCache = nTot`) strictly cuts per-update LLM invocation cost `nDelta * cLlm < nTot * cLlm` for `cLlm >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SemMV Materialized Semantic-View Incremental-Maintenance Speedup Bound) (Python `0/0/0`, `c1ac6fcd6e4eb2e8`):** exact-Q/integer verification.
