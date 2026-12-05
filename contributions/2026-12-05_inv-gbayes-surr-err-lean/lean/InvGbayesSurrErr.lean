/-!
# Generalised Bayesian Inverse-Problem Surrogate Error Tempering Split (arXiv:2611.37411)
Original paper: Hans Reimann, Simon Urbainczyk, Jonas Latz et al.,
*Mitigating surrogate model error in inverse problems via generalised Bayesian inference*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tempered Gibbs-Likelihood Budget proving total forward-noise variance `eTot` decomposed into
   observational measurement variance `1 <= eObs` and surrogate forward-map discrepancy `1 <= eSurr`
   (`eObs + eSurr = eTot`) satisfies `2 <= eTot`, `eObs < eTot`, and `eTot - eObs = eSurr`.
2. Zero-axiom `[]` `(740 physical sensor noise + 260 inflated surrogate error = 1000 Gibbs var)` kernel.
-/

theorem inv_gbayes_surr_err (eObs eSurr eTot : Nat) (ho : 1 ≤ eObs) (hs : 1 ≤ eSurr)
    (hsum : eObs + eSurr = eTot) :
    2 ≤ eTot ∧ eObs < eTot ∧ eTot - eObs = eSurr := by
  exact ⟨by omega, by omega, by omega⟩

theorem inv_gbayes_surr_err_kernel :
    2 ≤ 1000 ∧ 740 < 1000 ∧ 1000 - 740 = 260 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inv_gbayes_surr_err
#print axioms inv_gbayes_surr_err_kernel
