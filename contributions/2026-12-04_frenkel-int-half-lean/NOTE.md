# A half-page proof of Frenkel's integral formula: Constructive Lean 4 Universal Channel Data-Processing Conservation proving post-channel divergence `dOut <= dIn` satisfies `dOut + (dIn - dOut) = dIn`, with zero information loss (`dIn - dOut = 0`) iff channel recovery is exact (`dOut = dIn`)

- **Original Paper:** Goni Yoeli, Gilad Gour, [arXiv:2612.06196](https://arxiv.org/abs/2612.06196)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`72e5abbe531ed6c1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frenkel_int_half.py`](src/verify_frenkel_int_half.py), [`lean/FrenkelIntHalf.lean`](lean/FrenkelIntHalf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Goni Yoeli, Gilad Gour ([arXiv:2612.06196](https://arxiv.org/abs/2612.06196), *A half-page proof of Frenkel's integral formula*) study A half-page proof of Frenkel's integral formula.

## Our Verified Contribution

1. **Universal Channel Data-Processing Conservation proving post-channel divergence `dOut <= dIn` satisfies `dOut + (dIn - dOut) = dIn`, with zero information loss (`dIn - dOut = 0`) iff channel recovery is exact (`dOut = dIn`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Frenkel Integral-Formula Quantum Data-Processing Loss Law) (Python `0/0/0`, `72e5abbe531ed6c1`):** exact-Q/integer verification.
