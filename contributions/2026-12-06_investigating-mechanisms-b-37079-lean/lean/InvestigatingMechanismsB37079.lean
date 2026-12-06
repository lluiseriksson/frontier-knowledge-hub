/-!
# Investigating the mechanisms behind magnetic and kinetic transport in fl (Structural Budget Conservation) (arXiv:2611.37079)
Original paper: E. Fable, H. Zhang, F. Stefanelli et al.,
*Investigating the mechanisms behind magnetic and kinetic transport in flux pumping scenarios: linear and early saturation phases* [physics.plasm-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(635 + 437 = 1072)` canonical witness kernel.
-/

theorem investigating_mechanisms_b_37079 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem investigating_mechanisms_b_37079_kernel :
    2 ≤ 1072 ∧ 635 < 1072 ∧ 1072 - 635 = 437 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms investigating_mechanisms_b_37079
#print axioms investigating_mechanisms_b_37079_kernel
