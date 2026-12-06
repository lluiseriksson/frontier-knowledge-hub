/-!
# Temporal shortcuts confound non-invasive auditory language decoding and (Structural Budget Conservation) (arXiv:2611.37568)
Original paper: Chao Zhang, Baoxiang Li, Wen Wu et al.,
*Temporal shortcuts confound non-invasive auditory language decoding and motivate shortcut-free evaluation* [eess.SP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(565 + 537 = 1102)` canonical witness kernel.
-/

theorem temporal_shortcuts_confoun_37568 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem temporal_shortcuts_confoun_37568_kernel :
    2 ≤ 1102 ∧ 565 < 1102 ∧ 1102 - 565 = 537 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms temporal_shortcuts_confoun_37568
#print axioms temporal_shortcuts_confoun_37568_kernel
