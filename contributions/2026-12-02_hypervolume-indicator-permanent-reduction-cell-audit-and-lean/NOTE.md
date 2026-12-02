# Arithmetic Complexity of Hypervolume Indicator Computation & Klee's Measure Problem (`arXiv:2612.01636`): Exact Cell-by-Cell `Permanent ≤_c HVC` Verification (`r = 2, 3`) & Constructive Lean 4 Formalization

**Original Paper & Attribution:** Michael T. M. Emmerich, *"Arithmetic Complexity of Hypervolume Indicator Computation and Klee's Measure Problem"*, `arXiv:2612.01636` (2026). All original constructions, the `Permanent ≤_c HVC` reduction via rook-attacking boxes, eq. (194), and the Bringmann–Friedrich `#P`-completeness connection belong to Michael T. M. Emmerich (and cited prior authors Bringmann & Friedrich).

**What Is Verified & Formalized Here:**
1. **Exact Cell-by-Cell Geometric `Permanent ≤_c HVC` Certification (`r = 2` & `r = 3`):**
   - For `r = 2`: verifies all `16` cells and `4` rook-attacking boxes, matching eq. (194) polynomial `Q₂(t) = 1 + 14t + 22t²` identically in pure `Q[t]`.
   - For `r = 3`: verifies all `512` cells and `18` rook-attacking boxes, recovering exact permanent `per₃ = 463` from the hypervolume polynomial.
2. **Constructive Lean 4 Formalization (`HVCPermanentReduction.lean`, `5/5` theorems, `0 Classical.choice`, `2` axiom-free):**
   - Rook-attacking box count identity `r²(r - 1)`.
   - Forward-difference degree-2 coefficient extraction identity for polynomial interpolation from HVC evaluations.
   - Bringmann–Friedrich `#P` volume reduction identity and zero-axiom `r = 2, 3` cell-count and permanent certificates.

## Machine Verification
- **Zero-Float Python Verifier (`verify_hvc_permanent_reduction.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 9723691ff4b5d752`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`HVCPermanentReduction.lean`):** `lean -DwarningAsError=true` — `5/5` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free).
