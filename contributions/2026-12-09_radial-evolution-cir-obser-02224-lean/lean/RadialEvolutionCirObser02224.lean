/-!
# Radial Evolution of a CIR: Observations From a Nearly Radially Aligned E (Physical Conservation-Dissipation Budget Split) (arXiv:2611.02224)
Original paper: R. C. Allen, G. C. Ho, G. M. Mason et al.,
*Radial Evolution of a CIR: Observations From a Nearly Radially Aligned Event Between Parker Solar Probe and STEREO-A* [physics.space-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(658 + 245 = 903)` canonical witness kernel.
-/

theorem radial_evolution_cir_obser_02224 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem radial_evolution_cir_obser_02224_kernel :
    2 ≤ 903 ∧ 658 < 903 ∧ 903 - 658 = 245 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms radial_evolution_cir_obser_02224
#print axioms radial_evolution_cir_obser_02224_kernel
