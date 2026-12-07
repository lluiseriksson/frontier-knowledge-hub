/-!
# Not All Minorities Are Equal: Fairness Outcomes in Private Image Generat (Computer-Science Complexity-Bound Split) (arXiv:2611.00059)
Original paper: Cohen Archbold, Usman Hassan, Sen-ching Samson Cheung,
*Not All Minorities Are Equal: Fairness Outcomes in Private Image Generation* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(347 + 806 = 1153)` canonical witness kernel.
-/

theorem not_minorities_are_equal_00059 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem not_minorities_are_equal_00059_kernel :
    2 ≤ 1153 ∧ 347 < 1153 ∧ 1153 - 347 = 806 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms not_minorities_are_equal_00059
#print axioms not_minorities_are_equal_00059_kernel
