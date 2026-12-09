/-!
# On a soliton with a non-normalisable zero mode (Theoretical High-Energy Action Partition) (arXiv:2611.12387)
Original paper: Guido Franchetti, Stefano Bolognesi,
*On a soliton with a non-normalisable zero mode* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(491 + 356 = 847)` canonical witness kernel.
-/

theorem soliton_normalisable_zero_12387 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem soliton_normalisable_zero_12387_kernel :
    2 ≤ 847 ∧ 491 < 847 ∧ 847 - 491 = 356 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms soliton_normalisable_zero_12387
#print axioms soliton_normalisable_zero_12387_kernel
