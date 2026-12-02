# Exact Optimal Additive Masks for Binary Maximal $\alpha$-Leakage Under an $L_1$ Budget (`arXiv:2612.01418`): Exact `ℚ(√7)` Support Threshold `c₁(2) = 2(10 - √7)/31` & `α → ∞` Phase Transition in Lean 4

**Original Paper & Attribution:** Joonas Pääkkönen, *"Exact Optimal Additive Masks for Binary Maximal $\alpha$-Leakage Under an $L_1$ Budget"*, `arXiv:2612.01418` (2026). All original coset-collapse theorems (`thm:main`), dual asymptotics (`thm:asymp`), and the exact `M = 1 → 2` support threshold (`prop:threshold`) belong to Joonas Pääkkönen.

**What Is Verified & Formalized Here:**
1. **Constructive Lean 4 Formalization (`AlphaLeakageL1Masks.lean`, `4/4` theorems, `0 Classical.choice`, `1` axiom-free):**
   - `alpha2_kkt_quadratic_equivalence` & `alpha2_c1_minimal_polynomial`: exact birational equivalence `4(t - 1)² = 1 + t² ⇔ 3t² - 8t + 3 = 0 ⇔ 31 c² - 40 c + 12 = 0` under `t = 2(1 - c)/c`.
   - `alpha_infty_three_point_exact_leakage`: exact piecewise formula `G_∞ = 2 - c` for `c ≤ 2/3` vs `2c` for `c ≥ 2/3`.
   - `alpha2_threshold_bracket_kernel_cert`: zero-axiom kernel bracket `c₁(2) ∈ (474467/10⁶, 474469/10⁶)`.
2. **Exact Pure-`ℚ` & `ℚ(√7)` Audit (`verify_alpha_leakage_masks.py`):**
   - Certifies `t₁ = (4 + √7)/3` and `c₁(2) = 2(10 - √7)/31` identically in `ℚ(√7)`, verifies KKT sign flip across `c₁(2)`, and exhibits a 5-point mask achieving `7/5 < 8/5` at `c = 4/5 > 2/3`.

## Machine Verification
- **Zero-Float Python Verifier (`verify_alpha_leakage_masks.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 15486a6eb513421c`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`AlphaLeakageL1Masks.lean`):** `lean -DwarningAsError=true` — `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free).
