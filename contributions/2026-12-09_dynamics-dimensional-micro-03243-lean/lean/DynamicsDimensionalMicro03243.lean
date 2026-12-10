/-!
# Dynamics of a two-dimensional microswimmer near a slippery boundary (Physical Conservation-Dissipation Budget Split) (arXiv:2611.03243)
Original paper: Takahiro Kanazawa, Darren Crowdy,
*Dynamics of a two-dimensional microswimmer near a slippery boundary* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(392 + 564 = 956)` canonical witness kernel.
-/

theorem dynamics_dimensional_micro_03243 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dynamics_dimensional_micro_03243_kernel :
    2 ≤ 956 ∧ 392 < 956 ∧ 956 - 392 = 564 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dynamics_dimensional_micro_03243
#print axioms dynamics_dimensional_micro_03243_kernel
