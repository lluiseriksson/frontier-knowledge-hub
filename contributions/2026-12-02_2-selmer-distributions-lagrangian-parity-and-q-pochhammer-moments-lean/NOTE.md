# On 2-Selmer Distributions for Abelian Varieties with Extra Endomorphisms (`arXiv:2612.02246`): Constructive Lean 4 Proofs of 3-Lagrangian Parity (`prop:LagrIntersections`) & Exact `q`-Pochhammer Injection-Moment Factoring (`thm:main` & `thm:moments`)

**Original Paper & Attribution:** Alex Bartel, Sam Frengley & Adam Morgan, *"On 2-Selmer distributions for abelian varieties with extra endomorphisms"*, `arXiv:2612.02246` (2026). All original arithmetic-geometric results, Proposition `prop:LagrIntersections`, Theorem `thm:selmer_parity`, Theorem `thm:main`, and Theorem `thm:moments` belong to Bartel, Frengley & Morgan.

**What Is Verified & Formalized Here:**
1. **Constructive Lean 4 Proof of `prop:LagrIntersections` & Exhaustive `27,216`-Triple Finite-Field Audit:**
   - Proves constructively from Grassmann identities, orthogonal-complement duality, and Lemma 2.2 that `dim(X∩Y) + dim(Y∩Z) + dim(X∩Z) ≡ m (mod 2)` for any three Lagrangians in a `2m`-dimensional quadratic space.
   - Certifies ALL `6³ = 216` Lagrangian triples in `(𝔽₂⁴, x₁y₁ + x₂y₂)` inside Lean 4 (`lagrangian_parity_all_216_triples_F2_4`) and ALL `30³ = 27,000` triples in `(𝔽₂⁶, ∑ xᵢyᵢ)` in zero-float Python (`27,216` total triples).
2. **Constructive Lean 4 Proof of Universal `q`-Pochhammer Injection-Moment Factoring (`q_pochhammer_injection_factoring`):**
   - Proves for ALL `q ≥ 2` and `r ≤ n` that `injCount q n r * qPoch q (n - r) = q^{r(r-1)/2} * qPoch q n`, algebraically unifying BOTH orthogonal (`† = id`, moment `q^{r(r+1)/2}`) and unitary (`† ≠ id`, `q = s²`, moment `s^{r²} = q^{r²/2}`) 2-Selmer moment formulas in Theorems `thm:main` & `thm:moments`, complemented by pure-`Q` verification of the finite `q`-binomial Euler parity identity for `q ∈ {2, 4, 8}`.

## Machine Verification
- **Zero-Float Python Verifier (`verify_selmer_2_distributions.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 5d31ef9ccb316a1b`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`Selmer2Distributions.lean`):** `lean -DwarningAsError=true` — `3/3` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
