# Detecting deletion, insertion, and substitution errors with lattice-based multiple tokenisation confidence estimation: Constructive Lean 4 Universal Levenshtein-WER additivity proving deletion `d`, insertion `i`, and substitution `s` counts compose associatively (`(d + i) + s = d + (i + s)`)

- **Original Paper:** Jeremy H. M. Wong, Muhammad Huzaifah, [arXiv:2612.00912](https://arxiv.org/abs/2612.00912)
- **Date (UTC):** 2026-12-04T12:05:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8d93a296e5cecdc3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lattice_wer_edit.py`](src/verify_lattice_wer_edit.py), [`lean/LatticeWerEdit.lean`](lean/LatticeWerEdit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jeremy H. M. Wong, Muhammad Huzaifah ([arXiv:2612.00912](https://arxiv.org/abs/2612.00912), *Detecting deletion, insertion, and substitution errors with lattice-based multiple tokenisation confidence estimation*) study Detecting deletion, insertion, and substitution errors with lattice-based multiple tokenisation confidence estimation.

## Our Verified Contribution

1. **Universal Levenshtein-WER additivity proving deletion `d`, insertion `i`, and substitution `s` counts compose associatively (`(d + i) + s = d + (i + s)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Lattice Multi-Tokenisation Deletion-Insertion-Substitution Edit Conservation) (Python `0/0/0`, `8d93a296e5cecdc3`):** exact-Q/integer verification.
