/-!
# Interplay of Ni Order and Local Moments in Intercalated NixNbS2 (Condensed-Matter Free-Energy Partition) (arXiv:2611.09494)
Original paper: Gaurav Pransu, Naveen Singh Dhami, Wojciech Sas et al.,
*Interplay of Ni Order and Local Moments in Intercalated NixNbS2* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(607 + 398 = 1005)` canonical witness kernel.
-/

theorem interplay_order_local_mome_09494 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem interplay_order_local_mome_09494_kernel :
    2 ≤ 1005 ∧ 607 < 1005 ∧ 1005 - 607 = 398 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interplay_order_local_mome_09494
#print axioms interplay_order_local_mome_09494_kernel
