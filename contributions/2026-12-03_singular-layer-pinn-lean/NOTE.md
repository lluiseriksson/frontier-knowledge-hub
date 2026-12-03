# Singular layer PINN methods for steep reaction-diffusion equations in convex polygonal domains: Constructive Lean 4 Universal Singular-Layer PDE Scale Balance & Quadratic Stiffness Blowup Theorem

- **Original Paper:** Gung-Min Gie, Youngjoon Hong, Chang-Yeol Jung, [arXiv:2612.02242](https://arxiv.org/abs/2612.02242)
- **Date (UTC):** 2026-12-03T17:03:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d3279b31c5611dc3`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_singular_layer_pinn.py`](src/verify_singular_layer_pinn.py), [`lean/SingularLayerPinn.lean`](lean/SingularLayerPinn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gung-Min Gie, Youngjoon Hong, Chang-Yeol Jung ([arXiv:2612.02242](https://arxiv.org/abs/2612.02242), *Singular layer PINN methods for steep reaction-diffusion equations in convex polygonal domains*) develop singular-layer PINNs resolving steep O(sqrt(eps)) boundary layers in singularly perturbed reaction-diffusion PDEs on polygons.

## Our Verified Contribution

1. **Universal Singular-Layer PDE Scale Balance & Quadratic Stiffness Blowup Theorem (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Boundary-Layer Residual Cancellation & Wall-Gradient Audit (Python `0/0/0`, `d3279b31c5611dc3`):** exact-Q/integer verification.
