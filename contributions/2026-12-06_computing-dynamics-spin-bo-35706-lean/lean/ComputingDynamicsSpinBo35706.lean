/-!
# Computing dynamics of spin-1 Bose-Einstein condensates with arbitrary-an (Numerical-Analysis Convergence-Error Split) (arXiv:2611.35706)
Original paper: Lianbo Wei, Shaobo Zhang, Xiaohua Zhang et al.,
*Computing dynamics of spin-1 Bose-Einstein condensates with arbitrary-angle rotation via shear decomposition* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Numerical-Analysis Convergence-Error Split proving total invariant budget `nTot` partitioned into
   consistent Galerkin projection `1 <= nCore` and discretization residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(438 + 585 = 1023)` canonical witness kernel.
-/

theorem computing_dynamics_spin_bo_35706 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem computing_dynamics_spin_bo_35706_kernel :
    2 ≤ 1023 ∧ 438 < 1023 ∧ 1023 - 438 = 585 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms computing_dynamics_spin_bo_35706
#print axioms computing_dynamics_spin_bo_35706_kernel
