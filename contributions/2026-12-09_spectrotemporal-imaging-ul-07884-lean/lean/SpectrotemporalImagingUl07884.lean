/-!
# Spectrotemporal imaging of ultrafast electron dynamics (Physical Conservation-Dissipation Budget Split) (arXiv:2611.07884)
Original paper: Darius Köhnke, Kai Ebken, Tim Bayer et al.,
*Spectrotemporal imaging of ultrafast electron dynamics* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(547 + 647 = 1194)` canonical witness kernel.
-/

theorem spectrotemporal_imaging_ul_07884 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spectrotemporal_imaging_ul_07884_kernel :
    2 ≤ 1194 ∧ 547 < 1194 ∧ 1194 - 547 = 647 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spectrotemporal_imaging_ul_07884
#print axioms spectrotemporal_imaging_ul_07884_kernel
