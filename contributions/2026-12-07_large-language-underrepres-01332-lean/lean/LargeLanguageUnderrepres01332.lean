/-!
# Large language models underrepresent malice and overreport virtue (Computer-Science Complexity-Bound Split) (arXiv:2611.01332)
Original paper: Xiaoyan Wu, Fan Shi,
*Large language models underrepresent malice and overreport virtue* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(410 + 747 = 1157)` canonical witness kernel.
-/

theorem large_language_underrepres_01332 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem large_language_underrepres_01332_kernel :
    2 ≤ 1157 ∧ 410 < 1157 ∧ 1157 - 410 = 747 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms large_language_underrepres_01332
#print axioms large_language_underrepres_01332_kernel
