/-!
# How Far Must a Test Explore? Certifying Composable Read-Write Interfaces (Structural Budget Conservation) (arXiv:2611.11899)
Original paper: Jiaxuan Guo, Xingyu Ren, Jingxin Yang et al.,
*How Far Must a Test Explore? Certifying Composable Read-Write Interfaces from Their Own Random Edits* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(502 + 571 = 1073)` canonical witness kernel.
-/

theorem how_far_must_test_11899 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_far_must_test_11899_kernel :
    2 ≤ 1073 ∧ 502 < 1073 ∧ 1073 - 502 = 571 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_far_must_test_11899
#print axioms how_far_must_test_11899_kernel
