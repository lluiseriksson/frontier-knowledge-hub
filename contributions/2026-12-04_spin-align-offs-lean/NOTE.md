# A new formalism for spin alignment with off-shell effects: Constructive Lean 4 Universal Off-Shell Spin-Density Split proving total Wigner spin-alignment tensor weight `sTot` partitioned into on-shell spectral contribution `sOn` and off-shell virtual contribution `1 <= sOff` (`sOn + sOff = sTot`) satisfies `sOn < sTot` and `sTot - sOn = sOff`.

- **Original Paper:** Wen-Bo Dong, Yi-Liang Yin, Qun Wang, [arXiv:2611.37467](https://arxiv.org/abs/2611.37467)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`690c2d82c26a0375`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spin_align_offs.py`](src/verify_spin_align_offs.py), [`lean/SpinAlignOffs.lean`](lean/SpinAlignOffs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wen-Bo Dong, Yi-Liang Yin, Qun Wang ([arXiv:2611.37467](https://arxiv.org/abs/2611.37467), *A new formalism for spin alignment with off-shell effects*) study A new formalism for spin alignment with off-shell effects.

## Our Verified Contribution

1. **Universal Off-Shell Spin-Density Split proving total Wigner spin-alignment tensor weight `sTot` partitioned into on-shell spectral contribution `sOn` and off-shell virtual contribution `1 <= sOff` (`sOn + sOff = sTot`) satisfies `sOn < sTot` and `sTot - sOn = sOff`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Vector-Meson Off-Shell Spin-Alignment On-Shell vs Virtual Tensor Split) (Python `0/0/0`, `690c2d82c26a0375`):** exact-Q/integer verification.
