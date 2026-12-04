/-!
# CAMEO Multimodal End-to-End Optimal-Control Stage-Cost Positivity Bound (arXiv:2612.05069)
Original paper: Tianyu Zhou, Zihao Liang, Zehui Lu, Shunan Yin, Shaoshuai Mou,
*CAMEO: Context-Aware Multimodal End-to-End Optimal Control*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal LQR-Style Quadratic Stage-Cost Non-Negativity proving that for non-negative state weight `q >= 0` and control weight `r >= 0` over any signed state/input `(x, u : Int)`, stage cost `q*(x*x) + r*(u*u)` is non-negative and dominates state cost `q*(x*x)`:
2. Zero-axiom `[]` `(q = 5, x = -3, r = 2, u = 4)` CAMEO stage-cost kernel.
-/

private theorem sq_nonneg (a : Int) : 0 ≤ a * a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have hNeg : 0 ≤ -a := by omega
    have hProd : 0 ≤ (-a) * (-a) := Int.mul_nonneg hNeg hNeg
    simpa [Int.neg_mul, Int.mul_neg, Int.neg_neg] using hProd

theorem cameo_opt_ctrl (q r x u : Int) (hQ : 0 ≤ q) (hR : 0 ≤ r) :
    0 ≤ q * (x * x) + r * (u * u) ∧ q * (x * x) ≤ q * (x * x) + r * (u * u) := by
  have h1 : 0 ≤ q * (x * x) := Int.mul_nonneg hQ (sq_nonneg x)
  have h2 : 0 ≤ r * (u * u) := Int.mul_nonneg hR (sq_nonneg u)
  exact ⟨by omega, by omega⟩

theorem cameo_opt_kernel :
    (0 : Int) ≤ 5 * ((-3) * (-3)) + 2 * (4 * 4) := by
  decide

#print axioms cameo_opt_ctrl
#print axioms cameo_opt_kernel
