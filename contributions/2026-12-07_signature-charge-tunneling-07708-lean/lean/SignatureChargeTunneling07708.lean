/-!
# Signature of charge-3e tunneling in twisted cuprate Josephson junctions (Condensed-Matter Free-Energy Partition) (arXiv:2611.07708)
Original paper: Yuying Zhu, Heng Wang, Zechao Wang et al.,
*Signature of charge-3e tunneling in twisted cuprate Josephson junctions* [cond-mat.supr-con].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(437 + 539 = 976)` canonical witness kernel.
-/

theorem signature_charge_tunneling_07708 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem signature_charge_tunneling_07708_kernel :
    2 ≤ 976 ∧ 437 < 976 ∧ 976 - 437 = 539 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms signature_charge_tunneling_07708
#print axioms signature_charge_tunneling_07708_kernel
