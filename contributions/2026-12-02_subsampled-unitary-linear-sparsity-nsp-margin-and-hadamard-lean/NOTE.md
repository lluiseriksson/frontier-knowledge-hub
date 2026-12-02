# A Linear Sparsity Guarantee on Random Supports for Subsampled Unitary Matrices (`arXiv:2612.01557`): Constructive Lean 4 Quantitative `(1/3)`-NSP Recovery Margin, Dyadic Batch Budget & Exact Walsh–Hadamard `H₈`/`H₁₆` Audit

**Original Paper & Attribution:** Zirui Chen, Yongsheng Zhang, Yifei Ji, Zhen Dong & Weijian Liu, *"A Linear Sparsity Guarantee on Random Supports for Subsampled Unitary Matrices"*, `arXiv:2612.01557` (2026). All original random-support linear sparsity theorems (`th:main`), Bernoulli–Gaussian dyadic batch approximations (`le:approx`), and null-space-property concentration proofs belong to Chen, Zhang, Ji, Dong & Liu.

**What Is Verified & Formalized Here:**
1. **Constructive Lean 4 Formalization (`UnitaryLinearSparsity.lean`, `4/4` theorems, `0 Classical.choice`):**
   - `nsp_one_third_implies_strict_bp_recovery`: proves constructively that `3 ‖h_S‖₁ ≤ ‖h‖₁` (eq. `eq:nsp`) implies strict Basis Pursuit recovery with explicit excess margin `‖x + h‖₁ ≥ ‖x‖₁ + (1/3) ‖h‖₁ > ‖x‖₁` for every nonzero `h ∈ ker(A)`.
   - `dyadic_batch_probability_budget`: exact geometric sum `∑_{j=1}^L a · 2^{-j} < a` (Lemma `le:approx`).
   - `walsh_hadamard_8_unitarity_and_incoherence`: Lean 4 kernel certificate of `H₈ H₈ᵀ = 8 I₈` and optimal `B = 1` incoherence.
   - `h8_subsampled_kernel_nsp_one_fourth`: constructive universal proof that every `h = a·r₆ + b·r₇` in the 2D nullspace of 6-of-8 subsampled `H₈` satisfies `4 |h_i| ≤ ‖h‖₁` (`1/4 ≤ 1/3` NSP).
2. **Exact Pure-`Q` Verifier (`verify_unitary_linear_sparsity.py`):**
   - Certifies `H₈` & `H₁₆` unitarity/`B=1`, `640` exact rational nullspace NSP + BP margin checks on 6-of-8 `H₈`, and dyadic batch budgets.

## Machine Verification
- **Zero-Float Python Verifier (`verify_unitary_linear_sparsity.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 3baa33ac045da9f0`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`UnitaryLinearSparsity.lean`):** `lean -DwarningAsError=true` — `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
