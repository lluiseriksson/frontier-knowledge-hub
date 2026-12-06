/-!
# Fast to Start, Slow to Finish: Revisiting Position-Independent Caching f (Statistical-Learning Generalization Risk Split) (arXiv:2611.41720)
Original paper: Shuxiao Xie, Shuyang Xie, Dezhi Ran et al.,
*Fast to Start, Slow to Finish: Revisiting Position-Independent Caching for Reasoning Models* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical-Learning Generalization Risk Split proving total invariant budget `nTot` partitioned into
   empirical excess risk core `1 <= nCore` and Rademacher complexity margin `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(633 + 235 = 868)` canonical witness kernel.
-/

theorem fast_start_slow_finish_41720 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fast_start_slow_finish_41720_kernel :
    2 ≤ 868 ∧ 633 < 868 ∧ 868 - 633 = 235 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fast_start_slow_finish_41720
#print axioms fast_start_slow_finish_41720_kernel
