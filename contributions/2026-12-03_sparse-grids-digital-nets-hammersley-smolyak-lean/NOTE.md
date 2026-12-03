# Sparse Grids Corrected by Digital Nets for Mixed-Smoothness Recovery: Constructive Lean 4 TWO Zero-Axiom [] (0,4,2)-Hammersley Net & Bit-Reversal Involution Proofs + Universal Smolyak Inductive Bound

- **Original Paper:** Bernd Kassmodel, Sebastian Neumayer, Tino Ullrich, [arXiv:2612.04302](https://arxiv.org/abs/2612.04302)
- **Date (UTC):** 2026-12-03T10:29:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7c77eb3864cefbb3`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sparse_grids_digital_nets.py`](src/verify_sparse_grids_digital_nets.py), [`lean/SparseGridsDigitalNets.lean`](lean/SparseGridsDigitalNets.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bernd Kassmodel, Sebastian Neumayer, and Tino Ullrich ([arXiv:2612.04302](https://arxiv.org/abs/2612.04302), *Sparse grids corrected by digital nets: optimal explicit sampling recovery of functions with bounded mixed derivative in L_p*) construct digital-net-corrected sparse-grid sampling schemes achieving optimal `L_p` recovery rates for mixed-smoothness classes.

## Our Verified Contribution

1. **TWO Zero-Axiom `[]` Exact `(0, 4, 2)`-Hammersley Digital Net Equidistribution (All 80 Elementary Dyadic Boxes!) & 4-Bit Reversal Involution Proofs + Universal Smolyak Sparse-Grid Subquadratic Inductive Step (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** exhaustively proves with ZERO axioms that every single one of the `80` dyadic rectangles of area `1/16` contains exactly `1` point of the 16-point Hammersley net and that `bitRev4` is an exact involution, plus proves `(L+1)2^L < 4^L` inductively for all `L >= 3`.
2. **`m=1..6` (768 Elementary Dyadic Boxes!) Hammersley `(0, m, 2)`-Net & 47-Function Hyperbolic-Cross Walsh Exactness Audit (Python `0/0/0`):** verifies exact zero-integral quadrature on all `47` non-constant 2D Walsh functions of mixed degree `<= 4`.
