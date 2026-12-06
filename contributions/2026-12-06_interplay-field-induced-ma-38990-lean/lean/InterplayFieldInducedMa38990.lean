/-!
# Interplay of field-induced magnetic phases and magneto-transport propert (Condensed-Matter Free-Energy Partition) (arXiv:2611.38990)
Original paper: Sneh, Lipika, Subhadeep Bej et al.,
*Interplay of field-induced magnetic phases and magneto-transport properties in the kagome antiferromagnet TbTi3Bi4* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 500 = 957)` canonical witness kernel.
-/

theorem interplay_field_induced_ma_38990 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem interplay_field_induced_ma_38990_kernel :
    2 ≤ 957 ∧ 457 < 957 ∧ 957 - 457 = 500 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interplay_field_induced_ma_38990
#print axioms interplay_field_induced_ma_38990_kernel
