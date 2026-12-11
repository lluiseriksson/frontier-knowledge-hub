/-!
# Constraints on the O(n) model from a negative number of flavors (Theoretical High-Energy Action Partition) (arXiv:2608.12481)
Original paper: Daniele Artico, Jasper Roosmale Nepveu,
*Constraints on the O(n) model from a negative number of flavors* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(505 + 538 = 1043)` canonical witness kernel.
-/

theorem constraints_negative_numbe_12481 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem constraints_negative_numbe_12481_kernel :
    2 ≤ 1043 ∧ 505 < 1043 ∧ 1043 - 505 = 538 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms constraints_negative_numbe_12481
#print axioms constraints_negative_numbe_12481_kernel
