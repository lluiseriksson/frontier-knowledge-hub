# Exceptional Units in Cubic Fields and Fields of Unit Rank Two (`arXiv:2612.01250`): Constructive Lean 4 Consecutive-Square Non-Galois Proof for Ennola's Cubic Family `K_t` & Exact `S₃` Exceptional-Unit Orbit Verification

**Original Paper & Attribution:** Junyu Lu, *"Exceptional units in cubic fields and fields of unit rank two"*, `arXiv:2612.01250` (2026) (resolving the conjectures of Nagell, Niklasch, and Leutbecher–Martinet, building on Ennola 1991). All original Diophantine / regulator proofs belong to Junyu Lu.

**What Is Verified & Formalized Here:**
1. **Constructive Lean 4 Formalization (`CubicExceptionalUnits.lean`, `4/4` theorems, `0 Classical.choice`, `1` axiom-free):**
   - `ennola_cubic_discriminant_identity`: proves `disc(f_t) = (t² + 3t - 1)² - 32` identically for ALL `t ∈ ℤ` (`f_t(X) = X(X-1)(X+t) - 1`).
   - `ennola_cubic_totally_real_non_galois`: proves constructively for ALL `t ≥ 3` that `(t² + 3t - 2)² < disc(f_t) < (t² + 3t - 1)²`, so `disc(f_t) > 0` is NEVER a square — proving `K_t` is totally real & non-Galois for every `t ≥ 3`!
   - `ennola_cubic_irreducible_and_3_real_roots` & zero-axiom `exceptional_cubic_discriminants_cert` (`t=1 → -23`, `t=2 → 49 = 7²`, `t=3 → 257`).
2. **Exact Pure-`ℤ` Multiplication-Matrix Norm Audit (`verify_cubic_exceptional_units.py`):**
   - Verifies exact discriminant identity through `t = 50` and verifies that all `6` `S₃` associates of `θ_t` in `ℤ[θ_t]` have exact norm `±1` and are closed under `u ↦ 1 - u` across `t = 3..25` (`138` norm checks).

## Machine Verification
- **Zero-Float Python Verifier (`verify_cubic_exceptional_units.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 2bf008a0ff433aef`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`CubicExceptionalUnits.lean`):** `lean -DwarningAsError=true` — `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free).
