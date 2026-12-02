# A Symbolic Approach to Two Half-Degree Phenomena in Hankel Determinants (`arXiv:2612.01583`): Constructive Lean 4 Proofs of `q`-Binomial Half-Degree & Binomial Invariance + Exact `ℚ[x]` Symbolic Audits Through `5×5`

**Original Paper & Attribution:** Kehan Chen, Lin Jiu & Wangwei Zhao, *"A Symbolic Approach to Two Half-Degree Phenomena in Hankel Determinants"*, `arXiv:2612.01583` (2026). All original umbral-calculus Hankel determinant theorems (`thm:InvariantBinomial`, `thm:HankelUmbral`, `thm:qUmbral`) belong to Chen, Jiu & Zhao.

**What Is Verified & Formalized Here:**
1. **Constructive Lean 4 Formalization (`HankelHalfDegree.lean`, `4/4` theorems, `0 Classical.choice`):**
   - `q_binomial_hankel_2x2_half_degree`: exact universal identity `a₀ a₂(x;q) - a₁(x;q)² = (a₀a₂ - a₁²) + (q - 1)a₀a₁x`, proving the `x²` term vanishes identically (degree drops from `2` to `1`, and to `0` at `q = 1`!).
   - `classical_binomial_hankel_2x2_invariant`, `det3_lower_unitriangular_row_invariance` (3×3 row-operation invariance), and `shifted_bernoulli_2x2_half_degree_cert`.
2. **Exact Pure-`ℚ[x]` Symbolic Determinant Verifier (`verify_hankel_half_degree.py`):**
   - Verifies exact degree-`0` binomial-transform Hankel invariance through `5×5` (`n = 1..4`) on Catalan, Bell, generic, and Bernoulli sequences; verifies shifted Bernoulli degrees `2, 3, 4` and reflection symmetry `D₁(1 - x) = (-1)^{n+1} D₁(x)`; and verifies the exact `q = 2` half-degree sequence `1, 3, 6` (exact half of naive `2, 6, 12`!).

## Machine Verification
- **Zero-Float Python Verifier (`verify_hankel_half_degree.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: d71c1a1932bb0b6a`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`HankelHalfDegree.lean`):** `lean -DwarningAsError=true` — `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free).
