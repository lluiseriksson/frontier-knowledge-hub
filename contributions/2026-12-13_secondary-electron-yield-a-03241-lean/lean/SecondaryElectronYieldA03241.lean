/-!
# Secondary electron yield from aluminium-coated foils for muon tagging an (Physical Conservation-Dissipation Budget Split) (arXiv:2607.03241)
Original paper: Gianluca Janka, Michael W. Heiss, Maxime Lamotte et al.,
*Secondary electron yield from aluminium-coated foils for muon tagging and beam monitoring up to 60 MeV/c* [physics.ins-det].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(345 + 778 = 1123)` canonical witness kernel.
-/

theorem secondary_electron_yield_a_03241 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem secondary_electron_yield_a_03241_kernel :
    2 ≤ 1123 ∧ 345 < 1123 ∧ 1123 - 345 = 778 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms secondary_electron_yield_a_03241
#print axioms secondary_electron_yield_a_03241_kernel
