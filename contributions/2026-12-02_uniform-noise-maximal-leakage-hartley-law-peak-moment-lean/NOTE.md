# Uniform Noise Minimises Maximal Leakage Under an Absolute-Moment Budget (`arXiv:2612.01399`): Constructive Lean 4 Discrete Peak–Moment Inequality (`lem:peak`) & Hartley-Type Law (`thm:main`)

**Original Paper & Attribution:** Joonas Pääkkönen, *"Uniform Noise Minimises Maximal Leakage under an Absolute-Moment Budget: A Hartley-Type Law"*, `arXiv:2612.01399` (2026). All original window bounds (`lem:window`), peak–moment inequalities (`lem:peak`), and Hartley-type laws (`thm:main`, `cor:moment`) belong to Joonas Pääkkönen.

**What Is Verified & Formalized Here:**
1. **Constructive Lean 4 Formalization (`HartleyUniformLeakage.lean`, `4/4` theorems, `0 Classical.choice`, `1` axiom-free):**
   - `peak_moment_pointwise_nonneg`: constructive proof that `(|y| - b)(f(y) - g(y)) ≥ 0` everywhere for any density `0 ≤ f ≤ M`.
   - `discrete_peak_moment_inequality`: constructive proof over arbitrary finite step-density lists that uniform `g` minimizes the absolute moment at equal mass.
   - `hartley_type_leakage_lower_bound`: constructive proof of `L ≥ 1 + ℓ/(4c)` from `L ≥ 1 + ℓM` and `4Mc ≥ 1`.
   - `uniform_beats_classical_noise_laws_cert`: zero-axiom certificate that Uniform strictly beats Triangular, Laplace, and Gaussian under both `L₁` and `L₂` moment budgets.
2. **Exact Pure-`ℚ` Audit (`verify_hartley_uniform_leakage.py`):**
   - Certifies exact equality for `U[-2c, 2c]` and strict excess for bimodal, asymmetric, and unimodal non-uniform step densities (`1`, `1/4`, `1/12`).

## Machine Verification
- **Zero-Float Python Verifier (`verify_hartley_uniform_leakage.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 97b468bfaa710d78`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`HartleyUniformLeakage.lean`):** `lean -DwarningAsError=true` — `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free).
