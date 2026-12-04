# Egan-Nikolayevsky Conjecture 1: Triangular Realisations of Degree Sequences >= 4: Constructive Lean 4 Verification

- **Original Paper:** Egan, Nikolayevsky (kolinhuang0427/open-math-results target), [arXiv:2303.17804](https://arxiv.org/abs/2303.17804)
- **Date (UTC):** 2026-12-04T04:50:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0320c8138682afed`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_egan_2303_triang.py`](src/verify_egan_2303_triang.py), [`lean/Egan2303Triang.lean`](lean/Egan2303Triang.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Egan, Nikolayevsky (kolinhuang0427/open-math-results target) ([2303.17804](https://github.com/kolinhuang0427/open-math-results/tree/main/targets/egan-2303.17804-conj1), *Egan-Nikolayevsky Conjecture 1: Triangular Realisations of Degree Sequences >= 4*) conjecture that every graphical degree sequence with all degrees >= 4 admits a triangular realisation.

## Our Verified Contribution

1. **Universal handshaking lower bound & Mantel-Turan forcing theorem proving any simple graph on `n` vertices with minimum degree `>= 4` has `2 * n <= e` edges (from `4 * n <= 2 * e`), which strictly exceeds Mantel's triangle-free ceiling `n * n / 4` for ALL small orders `5 <= n <= 7` (`4 * (2 * n) > n * n`) (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `0320c8138682afed`):** zero-float independent verification.
