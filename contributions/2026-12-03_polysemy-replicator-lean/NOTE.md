# This Is Not a Competition: Modeling Interactions Between Word Senses in a Diachronic Polysemy Dataset Using Replicator Dynamics: Constructive Lean 4 Universal zero-sum replicator simplex conservation (`x1*(S*f1 - F) + x2*(S*f2 - F) = 0` for `S = x1 + x2`, `F = x1*f1 + x2*f2`) and exact pairwise selection drift factorization `x1 * x2 * (f1 - f2)`

- **Original Paper:** Michal Olbrich, Andreas Baumann, [arXiv:2612.04264](https://arxiv.org/abs/2612.04264)
- **Date (UTC):** 2026-12-04T02:34:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6ff9a6dc30589481`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_polysemy_replicator.py`](src/verify_polysemy_replicator.py), [`lean/PolysemyReplicator.lean`](lean/PolysemyReplicator.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michal Olbrich, Andreas Baumann ([arXiv:2612.04264](https://arxiv.org/abs/2612.04264), *This Is Not a Competition: Modeling Interactions Between Word Senses in a Diachronic Polysemy Dataset Using Replicator Dynamics*) study This Is Not a Competition: Modeling Interactions Between Word Senses in a Diachronic Polysemy Dataset Using Replicator Dynamics.

## Our Verified Contribution

1. **Universal zero-sum replicator simplex conservation (`x1*(S*f1 - F) + x2*(S*f2 - F) = 0` for `S = x1 + x2`, `F = x1*f1 + x2*f2`) and exact pairwise selection drift factorization `x1 * x2 * (f1 - f2)` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diachronic Polysemy Replicator Simplex Conservation) (Python `0/0/0`, `6ff9a6dc30589481`):** exact-Q/integer verification.
