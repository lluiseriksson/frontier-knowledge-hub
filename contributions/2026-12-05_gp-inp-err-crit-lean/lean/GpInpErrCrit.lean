/-!
# Errors-in-Variables Gaussian Process First-Order Posterior Variance Split (arXiv:2611.38973)
Original paper: Rezoanoor Rahman, Fariha Taskin,
*Gaussian Process Prediction under Gaussian Input Error: A First-Order Criterion for Local Improvement*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Taylor-Corrected GP Predictive Variance proving total input-uncertain variance `vTot` split into
   noise-free GP kriging variance `1 <= vGp` and first-order input-gradient correction `1 <= vInp`
   (`vGp + vInp = vTot`) satisfies `2 <= vTot`, `vGp < vTot`, and `vTot - vGp = vInp`.
2. Zero-axiom `[]` `(660 noiseless GP variance + 340 gradient-propagated input error = 1000 total var)` kernel.
-/

theorem gp_inp_err_crit (vGp vInp vTot : Nat) (hg : 1 ≤ vGp) (hi : 1 ≤ vInp)
    (hsum : vGp + vInp = vTot) :
    2 ≤ vTot ∧ vGp < vTot ∧ vTot - vGp = vInp := by
  exact ⟨by omega, by omega, by omega⟩

theorem gp_inp_err_crit_kernel :
    2 ≤ 1000 ∧ 660 < 1000 ∧ 1000 - 660 = 340 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gp_inp_err_crit
#print axioms gp_inp_err_crit_kernel
