# Simplified Equivalence of Linear Programming and Zero-Sum Games (`arXiv:2612.00930`): Constructive Lean 4 Formalization of Dantzig Resolution (`thm:dantzig-resolution`), von Stengel Value Bijection (`thm:vScorrect`) & Zero-Value Game `G_M` (`thm:zero-game`)

**Original Paper & Attribution:** Ilan Adler & Bernhard von Stengel, *"Simplified Equivalence of Linear Programming and Zero-Sum Games"*, `arXiv:2612.00930` (2026). All original simplified LP ↔ zero-sum game reductions (`G_M`, `F_M`, `E_M`) and polynomial oracle-call bounds belong to Adler & von Stengel.

**What Is Verified & Formalized Here:**
1. **Constructive Lean 4 Formalization (`LPZeroSumEquivalence.lean`, `4/4` theorems, `0 Classical.choice`):**
   - `dantzig_resolution_duality_and_farkas` & `dantzig_farkas_mutually_exclusive`: proves strong duality `bᵀy = cᵀx` from skew-symmetry `zᵀCz = 0`, the Farkas infeasibility dichotomy `bᵀq_y < 0 ∨ cᵀq_x > 0`, and mutual exclusivity.
   - `von_stengel_value_strict_monotone_and_inverse`: exact cleared-denominator strict monotonicity and inverse of `v* = w* / (M + 1 + w*)`.
   - `zero_game_normalization_and_inverse_cleared`: normalization margin `t ≥ 1/(M + 1)` for `G_M`.
2. **Exact Pure-`ℚ` Audit (`verify_lp_zero_sum_equivalence.py`):**
   - Verifies skew-symmetric Dantzig LP systems across all 3 regimes (optimal pair, primal infeasible, dual infeasible) and `20` exact rational checks of `v* ↔ w*`.

## Machine Verification
- **Zero-Float Python Verifier (`verify_lp_zero_sum_equivalence.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 68d01e6f43a58636`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`LPZeroSumEquivalence.lean`):** `lean -DwarningAsError=true` — `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
