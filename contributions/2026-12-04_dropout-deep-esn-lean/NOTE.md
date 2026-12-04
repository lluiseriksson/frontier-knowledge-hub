# Understanding the Role of Dropout in Deep Echo State Networks: Constructive Lean 4 Universal Reservoir-Dropout Conservation proving active reservoir neurons `nAct` plus dropped neurons `nDrop` (`nAct + nDrop = nRes`) across `L >= 1` stacked ESN layers preserve `L * nAct + L * nDrop = L * nRes`

- **Original Paper:** Mario Mallea, Àngela Nebot, Francisco Mugica, [arXiv:2612.05500](https://arxiv.org/abs/2612.05500)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee08dcff7ea519da`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dropout_deep_esn.py`](src/verify_dropout_deep_esn.py), [`lean/DropoutDeepEsn.lean`](lean/DropoutDeepEsn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mario Mallea, Àngela Nebot, Francisco Mugica ([arXiv:2612.05500](https://arxiv.org/abs/2612.05500), *Understanding the Role of Dropout in Deep Echo State Networks*) study Understanding the Role of Dropout in Deep Echo State Networks.

## Our Verified Contribution

1. **Universal Reservoir-Dropout Conservation proving active reservoir neurons `nAct` plus dropped neurons `nDrop` (`nAct + nDrop = nRes`) across `L >= 1` stacked ESN layers preserve `L * nAct + L * nDrop = L * nRes` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Deep Echo State Network Dropout Reservoir-Unit Partition Conservation) (Python `0/0/0`, `ee08dcff7ea519da`):** exact-Q/integer verification.
