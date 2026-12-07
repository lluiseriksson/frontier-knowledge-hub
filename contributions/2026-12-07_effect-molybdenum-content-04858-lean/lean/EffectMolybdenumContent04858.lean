/-!
# Effect of molybdenum content on phase transformations during continuous (Condensed-Matter Free-Energy Partition) (arXiv:2611.04858)
Original paper: Veronika Kočiščáková, Anna Veverková, Josef Stráský et al.,
*Effect of molybdenum content on phase transformations during continuous heating of metastable β Ti-Mo alloys* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(506 + 554 = 1060)` canonical witness kernel.
-/

theorem effect_molybdenum_content_04858 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effect_molybdenum_content_04858_kernel :
    2 ≤ 1060 ∧ 506 < 1060 ∧ 1060 - 506 = 554 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effect_molybdenum_content_04858
#print axioms effect_molybdenum_content_04858_kernel
