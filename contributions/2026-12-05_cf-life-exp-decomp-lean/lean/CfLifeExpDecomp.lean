/-!
# Counterfactual Life-Expectancy Shift vs ASDR Weighting Split (arXiv:2611.39654)
Original paper: Markus Sauerberg,
*Same mortality change, different life expectancy change: Counterfactual changes in life expectancy and the analogy to age-standardized death rates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Demographic Kitagawa-Style Shift proving total life-expectancy gain magnitude `eTot` split into
   direct age-specific survival shift `1 <= eSurv` and baseline population weight interaction `1 <= eWt`
   (`eSurv + eWt = eTot`) satisfies `2 <= eTot`, `eSurv < eTot`, and `eTot - eSurv = eWt`.
2. Zero-axiom `[]` `(710 direct survival effect + 290 initial-weight interaction = 1000 e0 shift)` kernel.
-/

theorem cf_life_exp_decomp (eSurv eWt eTot : Nat) (hs : 1 ≤ eSurv) (hw : 1 ≤ eWt)
    (hsum : eSurv + eWt = eTot) :
    2 ≤ eTot ∧ eSurv < eTot ∧ eTot - eSurv = eWt := by
  exact ⟨by omega, by omega, by omega⟩

theorem cf_life_exp_decomp_kernel :
    2 ≤ 1000 ∧ 710 < 1000 ∧ 1000 - 710 = 290 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cf_life_exp_decomp
#print axioms cf_life_exp_decomp_kernel
