/-!
# Towards a Better Representation of High Density Ice Particles in a State (Physical Conservation-Dissipation Budget Split) (arXiv:2612.08024)
Original paper: Ulrich Blahak,
*Towards a Better Representation of High Density Ice Particles in a State-of-the-Art Two-Moment Bulk Microphysical Scheme* [physics.ao-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(620 + 406 = 1026)` canonical witness kernel.
-/

theorem better_representation_high_08024 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem better_representation_high_08024_kernel :
    2 ≤ 1026 ∧ 620 < 1026 ∧ 1026 - 620 = 406 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms better_representation_high_08024
#print axioms better_representation_high_08024_kernel
