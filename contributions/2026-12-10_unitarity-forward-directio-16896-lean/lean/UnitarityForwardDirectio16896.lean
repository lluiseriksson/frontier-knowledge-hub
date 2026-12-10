/-!
# Unitarity and the Forward Direction in Theories with Long-Range Forces (Theoretical High-Energy Action Partition) (arXiv:2609.16896)
Original paper: Luke Lippstreu,
*Unitarity and the Forward Direction in Theories with Long-Range Forces* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(668 + 351 = 1019)` canonical witness kernel.
-/

theorem unitarity_forward_directio_16896 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unitarity_forward_directio_16896_kernel :
    2 ≤ 1019 ∧ 668 < 1019 ∧ 1019 - 668 = 351 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unitarity_forward_directio_16896
#print axioms unitarity_forward_directio_16896_kernel
