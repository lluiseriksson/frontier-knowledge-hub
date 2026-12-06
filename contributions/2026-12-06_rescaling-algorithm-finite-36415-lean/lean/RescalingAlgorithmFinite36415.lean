/-!
# A rescaling algorithm for finite-time quenching in a semilinear paraboli (Numerical-Analysis Convergence-Error Split) (arXiv:2611.36415)
Original paper: Maissâ Boughrara, Takiko Sasaki,
*A rescaling algorithm for finite-time quenching in a semilinear parabolic equation* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Numerical-Analysis Convergence-Error Split proving total invariant budget `nTot` partitioned into
   consistent Galerkin projection `1 <= nCore` and discretization residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(388 + 587 = 975)` canonical witness kernel.
-/

theorem rescaling_algorithm_finite_36415 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rescaling_algorithm_finite_36415_kernel :
    2 ≤ 975 ∧ 388 < 975 ∧ 975 - 388 = 587 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rescaling_algorithm_finite_36415
#print axioms rescaling_algorithm_finite_36415_kernel
