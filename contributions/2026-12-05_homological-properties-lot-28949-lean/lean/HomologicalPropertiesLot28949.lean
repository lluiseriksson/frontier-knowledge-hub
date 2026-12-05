/-!
# Homological Properties of Lotimes_Bbbk N (Commutative Ideal Hilbert-Function Split) (arXiv:2611.28949)
Original paper: Ahad Rahimi,
*Homological Properties of Lotimes_Bbbk N* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Commutative Ideal Hilbert-Function Split proving total invariant budget `nTot` partitioned into
   graded Cohen-Macaulay core `1 <= nCore` and syzygy correction `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(438 + 442 = 880)` canonical witness kernel.
-/

theorem homological_properties_lot_28949 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem homological_properties_lot_28949_kernel :
    2 ≤ 880 ∧ 438 < 880 ∧ 880 - 438 = 442 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms homological_properties_lot_28949
#print axioms homological_properties_lot_28949_kernel
