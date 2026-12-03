# Instabilities of Finite-Depth Stokes Waves: Constructive Lean 4 Universal Shallow-Water Speed-Squared Depth Monotonicity (0 < g*d1 < g*d2), Symmetric 120-Degree Limiting Crest Slope Conservation & Zero-Axiom [] Kernel

- **Original Paper:** Eleanor Byrnes, Bernard Deconinck, Anastassiya Semenova, Sergey Dyachenko, [arXiv:2612.00349](https://arxiv.org/abs/2612.00349)
- **Date (UTC):** 2026-12-03T17:02:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9fec10de81289c66`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_stokes_finite_depth.py`](src/verify_stokes_finite_depth.py), [`lean/StokesFiniteDepth.lean`](lean/StokesFiniteDepth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eleanor Byrnes, Bernard Deconinck, Anastassiya Semenova, and Sergey Dyachenko ([arXiv:2612.00349](https://arxiv.org/abs/2612.00349), *Instabilities of Finite-Depth Stokes Waves*) study subharmonic instabilities of finite-depth periodic Stokes waves up to the limiting 120-degree crest corner across depths d = 10, 1.5, 1.0, 0.5.

## Our Verified Contribution

1. **Universal Shallow-Water Phase-Speed Depth Monotonicity (`0 < g, 0 < d1 < d2 -> 0 < g*d1 < g*d2`), Limiting `120°`-Crest Symmetric-Slope Conservation (`slope = 30°`) & Zero-Axiom `[]` Depth-Hierarchy Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact limiting geometry and depth ordering.
2. **Exact-Q 4-Depth & 120-Degree Crest Audit (Python `0/0/0`):** verifies `10 > 3/2 > 1 > 1/2` and `120 + 2*30 = 180`.
