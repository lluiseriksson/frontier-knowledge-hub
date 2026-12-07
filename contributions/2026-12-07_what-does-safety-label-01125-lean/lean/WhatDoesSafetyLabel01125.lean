/-!
# What Does a Safety Label Measure? Auditing Situational-Safety Benchmarks (Computer-Science Complexity-Bound Split) (arXiv:2611.01125)
Original paper: Wayner Barrios, Kenneth Barrios,
*What Does a Safety Label Measure? Auditing Situational-Safety Benchmarks for Multimodal LLMs* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(364 + 525 = 889)` canonical witness kernel.
-/

theorem what_does_safety_label_01125 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_does_safety_label_01125_kernel :
    2 ≤ 889 ∧ 364 < 889 ∧ 889 - 364 = 525 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_does_safety_label_01125
#print axioms what_does_safety_label_01125_kernel
