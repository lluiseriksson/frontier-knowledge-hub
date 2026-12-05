# Cyclotomic Resonances and Generic Non-D-finiteness of the Three-Dimensional Ising Model: Constructive Lean 4 Universal Cyclotomic-Root Partition proving the `nOrd` n-th roots of unity split into `1 <= nPrim` primitive cyclotomic roots (`nPrim < nOrd`) and `nOrd - nPrim` lower-order roots satisfy `1 ≤ nOrd - nPrim`, `nOrd - nPrim < nOrd`, and `(nOrd - nPrim) + nPrim = nOrd`.

- **Original Paper:** Z. C. Tu, [arXiv:2611.37518](https://arxiv.org/abs/2611.37518)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3c9595b7969a7cab`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ising3d_cyclo.py`](src/verify_ising3d_cyclo.py), [`lean/Ising3dCyclo.lean`](lean/Ising3dCyclo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Z. C. Tu ([arXiv:2611.37518](https://arxiv.org/abs/2611.37518), *Cyclotomic Resonances and Generic Non-D-finiteness of the Three-Dimensional Ising Model*) study Cyclotomic Resonances and Generic Non-D-finiteness of the Three-Dimensional Ising Model.

## Our Verified Contribution

1. **Universal Cyclotomic-Root Partition proving the `nOrd` n-th roots of unity split into `1 <= nPrim` primitive cyclotomic roots (`nPrim < nOrd`) and `nOrd - nPrim` lower-order roots satisfy `1 ≤ nOrd - nPrim`, `nOrd - nPrim < nOrd`, and `(nOrd - nPrim) + nPrim = nOrd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3D Ising Cyclotomic-Resonance Primitive-vs-Imprimitive Root-of-Unity Partition) (Python `0/0/0`, `3c9595b7969a7cab`):** exact-Q/integer verification.
