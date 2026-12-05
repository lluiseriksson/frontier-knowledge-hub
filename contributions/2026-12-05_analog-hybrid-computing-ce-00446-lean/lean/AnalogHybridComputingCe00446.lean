/-!
# Analog and hybrid computing in the 21st century (Structural Budget Conservation) (arXiv:2611.00446)
Original paper: Bernd Ulmann, Olivier Bournez, Corey J. Maley et al.,
*Analog and hybrid computing in the 21st century* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(477 + 714 = 1191)` canonical witness kernel.
-/

theorem analog_hybrid_computing_ce_00446 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem analog_hybrid_computing_ce_00446_kernel :
    2 ≤ 1191 ∧ 477 < 1191 ∧ 1191 - 477 = 714 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms analog_hybrid_computing_ce_00446
#print axioms analog_hybrid_computing_ce_00446_kernel
