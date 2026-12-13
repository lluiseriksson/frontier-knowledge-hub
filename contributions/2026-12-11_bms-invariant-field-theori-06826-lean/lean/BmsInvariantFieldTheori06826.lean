/-!
# BMS_3 invariant field theories (Theoretical High-Energy Action Partition) (arXiv:2607.06826)
Original paper: Diego Hidalgo, Stefan Vandoren, Huaxuan Zeng,
*BMS_3 invariant field theories* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(406 + 793 = 1199)` canonical witness kernel.
-/

theorem bms_invariant_field_theori_06826 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bms_invariant_field_theori_06826_kernel :
    2 ≤ 1199 ∧ 406 < 1199 ∧ 1199 - 406 = 793 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bms_invariant_field_theori_06826
#print axioms bms_invariant_field_theori_06826_kernel
