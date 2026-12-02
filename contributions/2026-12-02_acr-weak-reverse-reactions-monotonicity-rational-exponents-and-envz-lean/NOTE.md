# How Far Does Absolute Concentration Robustness Survive Weak Reverse Reactions? (`arXiv:2612.01996`): Constructive Lean 4 Formalization of Minimal ACR Monotonicity (`thm:minimal`), Rational-Exponent Realization (`thm:realize`) & EnvZ–OmpR Limit (`thm:envz`)

**Original Paper & Attribution:** Sibo Peng, Chen Deng & Yuntao Zou, *"How far does absolute concentration robustness survive weak reverse reactions?"*, `arXiv:2612.01996` (2026). All original mass-action ACR perturbation theorems (`thm:minimal`, `thm:identity`, `thm:realize`, `thm:envz`, `thm:stochastic`) belong to Peng, Deng & Zou.

**What Is Verified & Formalized Here:**
1. **Constructive Lean 4 Proofs (`ACRWeakReverse.lean`, `4/4` theorems, `0 Classical.choice`, `1` axiom-free):**
   - `minimal_acr_a_of_b_strictly_increasing`: proves the exact factored difference identity for `a(b₂) - a(b₁)` over `Int`, establishing strict monotonicity of the steady-state `a`-coordinate for ALL positive rate constants `κ₁, κ₂, μ₁, μ₂, ε > 0` and `0 < b₁ < b₂`.
   - `minimal_acr_bplus_residual_identity`: exact cleared-denominator proof of `b_+ - δκ₁/(εμ₂) = μ₁a_+/(μ₂b_+)`.
   - `rational_exponent_steady_state_and_ray`: exact iff characterization of `a^k - 1 = ε(b^{2k} - 1)/(ε + b^k)` and ray conservation `U = mT ⇔ y = m(a + b)` for the rational-exponent family `kB → kA, kA+kB → 2kB, A+mY ⇄ C`.
   - `envz_ompr_exact_limit_delta_one_tenth`: zero-axiom kernel verification of the exact EnvZ–OmpR limit `189/12140` at `δ = 1/10`.
2. **Exact Pure-`Q` Mass-Action Audit (`verify_acr_weak_reverse.py`):**
   - Verifies `24` minimal-ACR parameter configs, `32` rational-exponent `(k, m) ∈ {1..4}²` configs, and exact flux balance `r₃ = r₄ = r₅ = r₆ = J` across all `8` species of the EnvZ–OmpR osmoregulation model (`a* = 3/4`).

## Machine Verification
- **Zero-Float Python Verifier (`verify_acr_weak_reverse.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 7f8e82ff891e4bc9`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`ACRWeakReverse.lean`):** `lean -DwarningAsError=true` — `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free).
