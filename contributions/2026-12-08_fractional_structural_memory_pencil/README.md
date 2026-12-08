# Mathematical Modeling of Structural Vibrations with Memory Effects

- **arXiv ID:** `2612.11066` (`math.OC`)
- **Author:** Ioannis Dassios
- **Paper:** *Mathematical Modeling of Structural Vibrations with Memory Effects*
- **Corpus Coordinates:** Batch 251 (`#1962`), `SW=19969`, `CN=18473`

## Summary of Verified Results

1. **Exact Memory-Kernel Structural Matrix Pencil $P_\alpha(s)$ & Resolvent Identity (`eq1`–`eq6`):**
   Pure-`Fraction` rational linear algebra on symmetric positive-definite mass/damping/stiffness triples $(M, C, K)$ certifies non-singularity $\det P_\alpha(s) \ne 0$ ($P_\alpha(s) = s^2 M + \phi_\alpha(s) C + K$), exact inverse solution $P_\alpha(s) Z(s) = H_\alpha(s)$, unimodular left-equivalence $T(s) P_\alpha(s) = A(s)$, and Rayleigh dissipation/kinetic-potential energy quadratic coercivity.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/FractionalStructuralMemoryPencil.lean` establishes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for structural matrix pencil symmetry, quadratic energy bounds, scalar frequency scaling, unimodular determinant multiplicativity, and resolvent preservation.

## Verification

- Python (`python -W error verify_fractional_structural_memory_pencil.py`): zero-float exact rational matrix-pencil verification.
- Lean 4.36.0 (`lean/FractionalStructuralMemoryPencil.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
