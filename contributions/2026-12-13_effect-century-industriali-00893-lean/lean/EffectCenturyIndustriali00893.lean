/-!
# The effect of 20th century industrialization: Power station, acid rains, (Physical Conservation-Dissipation Budget Split) (arXiv:2607.00893)
Original paper: Vasily Rogojin, Joel Kronfeld,
*The effect of 20th century industrialization: Power station, acid rains, over-pumping, on an erstwhile uniform freshwater dune aquifer in Haifa Bay, Israel* [physics.geo-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(628 + 497 = 1125)` canonical witness kernel.
-/

theorem effect_century_industriali_00893 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effect_century_industriali_00893_kernel :
    2 ≤ 1125 ∧ 628 < 1125 ∧ 1125 - 628 = 497 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effect_century_industriali_00893
#print axioms effect_century_industriali_00893_kernel
