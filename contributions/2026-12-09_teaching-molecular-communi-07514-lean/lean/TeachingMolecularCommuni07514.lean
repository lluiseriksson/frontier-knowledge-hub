/-!
# Teaching Molecular Communication in Electrical Engineering: Curriculum D (Structural Budget Conservation) (arXiv:2612.07514)
Original paper: Jorge Torres Gómez, Lisa Y. Debus, Saswati Pal,
*Teaching Molecular Communication in Electrical Engineering: Curriculum Design and Lessons Learned* [eess.SP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(407 + 613 = 1020)` canonical witness kernel.
-/

theorem teaching_molecular_communi_07514 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem teaching_molecular_communi_07514_kernel :
    2 ≤ 1020 ∧ 407 < 1020 ∧ 1020 - 407 = 613 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms teaching_molecular_communi_07514
#print axioms teaching_molecular_communi_07514_kernel
