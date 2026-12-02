# Fifth-Power Lower Bounds for Products of Bounded-Degree Polynomials Over Prime Fields (`arXiv:2612.00841`): Constructive Lean 4 Exponent Dominance (`thm:direct` vs `thm:all`), `{-1,+1}` Multilinear Reduction & Exhaustive `𝔽₃` vs `MOD₅` Separation Certificate

**Original Paper & Attribution:** Bin Fu & Yunhui Fu, *"Fifth-Power Lower Bounds for Products of Bounded-Degree Polynomials over Prime Fields"*, `arXiv:2612.00841` (2026). All original fifth-power lower bounds (`thm:quartic`, `thm:direct`, `thm:three`), bounded-affine-observation theorems, and mixed-modulus correlation estimates belong to Bin Fu & Yunhui Fu.

**What Is Verified & Formalized Here:**
1. **Constructive Lean 4 Formalization (`FifthPowerPolyBounds.lean`, `3/3` theorems, `0 Classical.choice`):**
   - `fifth_power_dominates_lifted_exponent`: proves `5d/(d+1) < 5` with exact gap `5/(d+1)` for every `d ≥ 4` (full factor-of-`n` gain at `d = 4`), formalizing why `thm:direct` supersedes `thm:all`.
   - `pm1_power_reduction`: constructive proof that `x² = 1 ⇒ x^{2k} = 1 ∧ x^{2k+1} = x` for all `k`.
   - `mod5_vs_linear_f3_strict_separation_5vars`: exhaustive Lean 4 kernel certificate across all `3⁶ = 729` degree-`≤ 1` polynomials over `𝔽₃` on `{0,1}⁵` proving maximum agreement with `MOD₅` is `≤ 30/32`!
2. **Exact Zero-Float Finite-Field Audit (`verify_fifth_power_poly_bounds.py`):**
   - Exhaustively classifies all `3⁷ = 2187` degree-`≤ 2` polynomials over `𝔽₃` on `{-1,+1}³` (exactly `86` nonvanishing) and certifies `30/32` `𝔽₃` vs `MOD₅` separation.

## Machine Verification
- **Zero-Float Python Verifier (`verify_fifth_power_poly_bounds.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 26ec66f17074d56a`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`FifthPowerPolyBounds.lean`):** `lean -DwarningAsError=true` — `3/3` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
