# SPHENE: Rethinking Oblivious ANN Indexes with Differential Privacy: Constructive Lean 4 Universal Oblivious-Bucket Padding Identity proving any two index buckets with true sizes `b1, b2 <= cap` padded with dummy entries `cap - b1`, `cap - b2` expose identical observable volume `b1 + (cap - b1) = b2 + (cap - b2) = cap`

- **Original Paper:** Xiaoyu Han, Ke Yi, [arXiv:2612.05609](https://arxiv.org/abs/2612.05609)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bce672178635b963`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sphene_obliv_ann.py`](src/verify_sphene_obliv_ann.py), [`lean/SpheneOblivAnn.lean`](lean/SpheneOblivAnn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoyu Han, Ke Yi ([arXiv:2612.05609](https://arxiv.org/abs/2612.05609), *SPHENE: Rethinking Oblivious ANN Indexes with Differential Privacy*) study SPHENE: Rethinking Oblivious ANN Indexes with Differential Privacy.

## Our Verified Contribution

1. **Universal Oblivious-Bucket Padding Identity proving any two index buckets with true sizes `b1, b2 <= cap` padded with dummy entries `cap - b1`, `cap - b2` expose identical observable volume `b1 + (cap - b1) = b2 + (cap - b2) = cap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SPHENE Oblivious DP-ANN Uniform Bucket-Padding Conservation) (Python `0/0/0`, `bce672178635b963`):** exact-Q/integer verification.
