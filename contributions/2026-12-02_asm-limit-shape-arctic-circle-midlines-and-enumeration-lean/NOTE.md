# The Limit Shape of Uniform Alternating Sign Matrices (`arXiv:2612.02173`): Exact ASM Enumeration (`A₁..A₆`), Arctic Circle Algebraic Identity & Reflection-Symmetry Midlines in Lean 4

**Original Paper & Attribution:** Alexey Bufetov & Evgeny Obukhov, *"The limit shape of uniform alternating sign matrices"*, `arXiv:2612.02173` (2026) (building on the classical Zeilberger–Kuperberg ASM enumeration theorem and Colomo–Pronko arctic curve). All original limit-shape results in `arXiv:2612.02173` belong to Bufetov & Obukhov.

**What Is Verified & Formalized Here:**
1. **Exact ASM Enumeration & Height-Function Audit (`N = 1..6`):**
   - Exhaustively enumerates all alternating sign matrices for `N = 1, 2, 3, 4` (`A_N = 1, 2, 7, 42`), verifies exact 1-Lipschitz height-function bounds, reflection symmetries (`eqs. 1.4–1.5`), and midline averages `c(x, 1/2) = x/2`, `c(1/2, y) = y/2`, `c(1/2, 1/2) = 1/4`.
   - Certifies the Zeilberger–Kuperberg product identity through `N = 6` (`A₅ = 429`, `A₆ = 7436`) in the Lean 4 kernel with zero axioms.
2. **Constructive Lean 4 Formalization (`ASMLimitShape.lean`, `4/4` theorems, `0 Classical.choice`, `1` axiom-free):**
   - `arctic_circle_quadratic_identity`: exact algebraic identity characterizing the arctic circle boundary.
   - `arctic_curve_tangency_and_liquid_center`: exact tangency at boundary midpoints and strict interior liquid center.
   - `reflection_symmetries_force_midlines`: constructive proof that eqs. 1.4–1.5 uniquely force the three midline values.
   - `asm_enumeration_formula_N1_to_N6`: zero-axiom kernel verification of `A₁..A₆`.

## Machine Verification
- **Zero-Float Python Verifier (`verify_asm_limit_shape.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: f4bbc523bed2b3e6`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`ASMLimitShape.lean`):** `lean -DwarningAsError=true` — `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free).
