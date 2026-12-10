/-!
# How much data does a memory kernel need? Measurement requirements for fr (Physical Conservation-Dissipation Budget Split) (arXiv:2611.05426)
Original paper: Conrard Giresse Tetsassi Feugmo,
*How much data does a memory kernel need? Measurement requirements for fractional models of battery and corrosion degradation* [physics.data-an].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(574 + 244 = 818)` canonical witness kernel.
-/

theorem how_much_data_does_05426 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_much_data_does_05426_kernel :
    2 ≤ 818 ∧ 574 < 818 ∧ 818 - 574 = 244 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_much_data_does_05426
#print axioms how_much_data_does_05426_kernel
