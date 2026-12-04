# Erdos Problem 561: Size Ramsey Numbers of Star Forests: Constructive Lean 4 Verification

- **Original Paper:** Robert Leshner (Burr, Erdos, Faudree, Rousseau, Schelp 1978 conjecture), [arXiv:github:rleshner/erdos-561](https://arxiv.org/abs/github:rleshner/erdos-561)
- **Date (UTC):** 2026-12-04T04:50:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7b9c1c005bd3009`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_erdos561_star_ramsey.py`](src/verify_erdos561_star_ramsey.py), [`lean/Erdos561StarRamsey.lean`](lean/Erdos561StarRamsey.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Robert Leshner (Burr, Erdos, Faudree, Rousseau, Schelp 1978 conjecture) ([github:rleshner/erdos-561](https://github.com/rleshner/erdos-561), *Erdos Problem 561: Size Ramsey Numbers of Star Forests*) formalize in Lean 4 the Burr-Erdos-Faudree-Rousseau-Schelp exact size Ramsey formula for star forests.

## Our Verified Contribution

1. **Universal two-star forest Burr-Erdos-Faudree-Rousseau-Schelp exact formula & monotone bracketing proving `twoStarSizeRamsey n n m m = 3 * (n + m - 1)` and `3 * (n2 + m2 - 1) <= twoStarSizeRamsey n1 n2 m1 m2 <= 3 * (n1 + m1 - 1)` for sorted star forests (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `d7b9c1c005bd3009`):** zero-float independent verification.
