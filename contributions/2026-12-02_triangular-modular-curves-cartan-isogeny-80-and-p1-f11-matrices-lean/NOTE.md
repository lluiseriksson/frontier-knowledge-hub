# Jacobian Quotients and Eisenstein-Type Congruences on Triangular Modular Curves (`arXiv:2612.01909`): First-Principles Pure-`ℤ` Certification of `M₀`, `R₀`, `h(R₀R₀ᵀ) = 6776 J₅₅` & Cartan Isogeny Quasi-Inverse (`[80]`) in Lean 4

**Original Paper & Attribution:** Devendra Tiwari, *"Jacobian Quotients and Eisenstein-Type Congruences on Triangular Modular Curves"*, `arXiv:2612.01909` (2026). All original triangular modular curve Jacobian constructions, Proposition `prop:incidence` (`M M^t = [10]`), eq. `eq:rrpoly`, and Proposition `prop:cartan` (the Cartan isogeny with kernel annihilated by `80`) belong to Devendra Tiwari.

**What Is Verified & Formalized Here:**
1. **First-Principles Pure-`ℤ` Construction & Exact Matrix Audit over `ℙ¹(𝔽₁₁)` (`verify_triangular_modular_cartan.py`):**
   - Constructs `M₀` (`12 × 66`) and the antipodal-involution matrix `R₀` (`55 × 66`) directly from `x ↦ a - b²/(x - a) (mod 11)`, verifying `M₀M₀ᵀ = 10 I₁₂ + J₁₂` and `R₀M₀ᵀ = J_{55×12}` (`R M^t = 0` on Jacobians).
   - Verifies the exact `55 × 55` pure-`ℤ` minimal-polynomial identity **`h(R₀R₀ᵀ) = 6776 · J₅₅`** for `h(X) = (X-8)(X-2)(X²-10X+5)`, `h(0) = 80`, plus exact nullities `(1, 20, 10, 24)` and Newton traces `tr(A¹..A⁴) = (330, 3300, 47520, 988680)` certifying `χ_{R₀R₀ᵀ}(X) = (X-30)(X-8)²⁰(X-2)¹⁰(X²-10X+5)¹²` identically!
2. **Constructive Lean 4 Formalization (`TriangularModularCartan.lean`, `3/3` theorems, `0 Classical.choice`, `1` axiom-free):**
   - `cartan_quasi_inverse_80_identity`: exact integral polynomial quasi-inverse `X(210 - 121X + 20X² - X³) + h(X) = 80`.
   - `jacobian_complementary_idempotent_algebra`: exact idempotent algebra for `1 - M^t M / 10`.
   - `triangular_modular_spectral_and_incidence_cert`: zero-axiom kernel verification of `h(30) = 55 · 6776`, traces, `gcd(80, 11) = 1`, and genus split `3 + 18 = 21`.

## Machine Verification
- **Zero-Float Python Verifier (`verify_triangular_modular_cartan.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 183aacdf1e219ab3`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`TriangularModularCartan.lean`):** `lean -DwarningAsError=true` — `3/3` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free).
