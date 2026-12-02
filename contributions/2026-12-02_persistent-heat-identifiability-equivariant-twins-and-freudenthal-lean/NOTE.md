# Persistent Heat-Diffusion Identifiability: Zero-Axiom Equivariant Twin Commutation, Freudenthal Box-Radius Bounds & Exact H_0 Persistence-Twin Audit

- **Original Paper:** Santiago Pineda Montoya, Edisson Gallego González, Jaiberth Porras Barrera & Johan Heriberto Rúa Muñoz, [arXiv:2612.02075](https://arxiv.org/abs/2612.02075)
- **Date (UTC):** 2026-12-02T23:17:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f0c63ea439465703`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `3` axiom-free)
- **Files:** [`src/verify_persistent_heat_twins.py`](src/verify_persistent_heat_twins.py), [`lean/PersistentHeatTwins.lean`](lean/PersistentHeatTwins.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Santiago Pineda Montoya, Edisson Gallego González, Jaiberth Porras Barrera, and Johan Heriberto Rúa Muñoz ([arXiv:2612.02075](https://arxiv.org/abs/2612.02075), *When Does Persistence Determine a Diffusing Signal? A Morse Criterion, Twin Images, and Finite Sampling*) prove Theorem `thm:A` (persistence diagrams of `e^{-tL} f` determine `f` iff no nonconstant Laplacian eigenvector is two-sided perfect; twin Hausdorff dimension `n - k + 1`) and Theorem `thm:images` (Freudenthal box radius `eps / ((m-1)^2 + (k-1)^2 + 1)` and exact half-turn twin images on uniform Freudenthal rectangles).

## Our Verified Contribution

1. **Zero-Axiom Equivariant Heat-Twin Proofs & Freudenthal Bounds (Lean 4):** Proves with ZERO axioms that any symmetry `R` commuting with `L` commutes with every power `L^m` (`L^m(Rf) = R(L^m f)`), proves distinct-twin involution symmetry (`thm:images`(2)), proves `thm:A` twin-dimension bounds `1 <= n-k+1 <= n` (full dimension `n` iff `k = 1`, Fiedler mode), proves positivity/symmetry/monotonicity of the Freudenthal box denominator `(m-1)^2 + (k-1)^2 + 1`, and certifies exact `L o R = R o L` on a `2x3` Freudenthal grid with zero axioms (`3/5` axiom-free).
2. **Exact Rational Heat-Kernel & `H_0` Sublevel Persistence-Twin Audit (Python `0/0/0`):** Builds uniform Freudenthal grids `(2,3), (3,3), (3,4), (4,4)`, verifies exact `L*R = R*L`, evolves asymmetric signals and their half-turns via degree-5 rational Taylor heat kernels at `t in {0, 1/10, 1/4, 1/2}`, and verifies 100% identical exact union-find `H_0` persistence diagrams on all `16` time slices despite distinct signals.
