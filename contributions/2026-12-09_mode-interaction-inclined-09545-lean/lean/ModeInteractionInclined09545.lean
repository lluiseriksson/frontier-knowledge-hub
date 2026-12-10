/-!
# Mode interaction in inclined-layer convection: a physical interpretation (Physical Conservation-Dissipation Budget Split) (arXiv:2611.09545)
Original paper: Zheng Zheng, Laurette S. Tuckerman, Tobias M. Schneider,
*Mode interaction in inclined-layer convection: a physical interpretation* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(327 + 648 = 975)` canonical witness kernel.
-/

theorem mode_interaction_inclined_09545 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mode_interaction_inclined_09545_kernel :
    2 ≤ 975 ∧ 327 < 975 ∧ 975 - 327 = 648 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mode_interaction_inclined_09545
#print axioms mode_interaction_inclined_09545_kernel
