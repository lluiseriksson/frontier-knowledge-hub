# Strategyproof Mechanisms Without Money for 2-Exchange Systems (`arXiv:2612.01278`): Constructive Lean 4 2-to-1 Charging Proof (`lem:nice-systems-2-cb`), BucketQuota Composition & Pure-`ℚ` `6.018`-Approximation Certificate

**Original Paper & Attribution:** Javier Cembrano, Max Klimm & Martin Knaack, *"Strategyproof Mechanisms Without Money for 2-Exchange Systems"*, `arXiv:2612.01278` (2026). All original 2-exchange mechanism designs, BucketQuota strategyproofness (`(b+1)/(b-1)`), and Corollary `cor:nice-systems` (`6.018`-approximation) belong to Cembrano, Klimm & Knaack.

**What Is Verified & Formalized Here:**
1. **Constructive Lean 4 Formalization (`TwoExchangeStrategyproof.lean`, `3/3` theorems, `0 Classical.choice`, `1` axiom-free):**
   - `greedy_two_exchange_2approx`: constructive 2-to-1 charging proof that `w(OPT) ≤ 2 · w(Greedy)` over arbitrary finite charge lists (`lem:nice-systems-2-cb`).
   - `bucket_quota_composition_identity`: exact cleared-denominator proof of `thm:nice-systems` ratio `2b(b+1) ln b / (b-1)²`.
   - `cor_nice_systems_6p018_kernel_cert`: zero-axiom kernel verification of `f(57/10) < 6.018` and `sp_factor(57/10) = 67/47 < 3/2`.
2. **Exact Pure-`ℚ` Log-Series Certification (`verify_2exchange_strategyproof.py`):**
   - Uses `57/10 = (3/2)⁴ · (152/135)` with exact alternating Taylor brackets in `ℚ` (zero floats!) to certify `f(57/10) < 6.018` and that `b = 5.72` strictly improves slightly over `b = 5.70`, plus Greedy 2-approximation audits on weighted `K₄` matchings.

## Machine Verification
- **Zero-Float Python Verifier (`verify_2exchange_strategyproof.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 271c6a33606be7d9`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`TwoExchangeStrategyproof.lean`):** `lean -DwarningAsError=true` — `3/3` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free).
