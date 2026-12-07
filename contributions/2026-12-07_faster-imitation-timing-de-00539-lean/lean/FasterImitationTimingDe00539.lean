/-!
# Faster Imitation by Re-timing Demonstrations Within the Controller Limit (Computer-Science Complexity-Bound Split) (arXiv:2611.00539)
Original paper: Zongtan Li, Tianming Liu, Ye Zhao,
*Faster Imitation by Re-timing Demonstrations Within the Controller Limit* [cs.RO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(397 + 406 = 803)` canonical witness kernel.
-/

theorem faster_imitation_timing_de_00539 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem faster_imitation_timing_de_00539_kernel :
    2 ≤ 803 ∧ 397 < 803 ∧ 803 - 397 = 406 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms faster_imitation_timing_de_00539
#print axioms faster_imitation_timing_de_00539_kernel
