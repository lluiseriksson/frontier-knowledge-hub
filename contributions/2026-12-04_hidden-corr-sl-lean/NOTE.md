# Supervised Learning with Hidden Correspondences: Constructive Lean 4 Universal bipartite matching-pair decomposition proving in an `n x n` feature-label product (`1 <= n`), the `n` true hidden pairs plus `n * (n - 1)` mismatched pairs partition exact `n * n` total pairs (`n + n * (n - 1) = n * n`)

- **Original Paper:** August Chen, Claudio Gentile, Haim Kaplan, Tomer Koren, [arXiv:2612.02241](https://arxiv.org/abs/2612.02241)
- **Date (UTC):** 2026-12-04T09:44:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7cdad820d226732d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hidden_corr_sl.py`](src/verify_hidden_corr_sl.py), [`lean/HiddenCorrSl.lean`](lean/HiddenCorrSl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

August Chen, Claudio Gentile, Haim Kaplan, Tomer Koren ([arXiv:2612.02241](https://arxiv.org/abs/2612.02241), *Supervised Learning with Hidden Correspondences*) study Supervised Learning with Hidden Correspondences.

## Our Verified Contribution

1. **Universal bipartite matching-pair decomposition proving in an `n x n` feature-label product (`1 <= n`), the `n` true hidden pairs plus `n * (n - 1)` mismatched pairs partition exact `n * n` total pairs (`n + n * (n - 1) = n * n`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hidden-Correspondence Supervised-Learning Bijection vs Candidate-Pair Identity) (Python `0/0/0`, `7cdad820d226732d`):** exact-Q/integer verification.
