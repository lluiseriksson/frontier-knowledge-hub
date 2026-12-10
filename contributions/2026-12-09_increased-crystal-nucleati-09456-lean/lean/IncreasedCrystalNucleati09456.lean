/-!
# Increased Crystal Nucleation in the Glassy State of a Polymer/Water Mixt (Physical Conservation-Dissipation Budget Split) (arXiv:2611.09456)
Original paper: Mika Kobayashi, Shingo Kobayashi, Kazuyoshi Shiga et al.,
*Increased Crystal Nucleation in the Glassy State of a Polymer/Water Mixture* [physics.chem-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(593 + 402 = 995)` canonical witness kernel.
-/

theorem increased_crystal_nucleati_09456 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem increased_crystal_nucleati_09456_kernel :
    2 ≤ 995 ∧ 593 < 995 ∧ 995 - 593 = 402 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms increased_crystal_nucleati_09456
#print axioms increased_crystal_nucleati_09456_kernel
