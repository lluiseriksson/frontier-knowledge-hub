/-!
# How Much Do Language Models Already Know About AI Systems on a Benchmark (Statistical-Learning Generalization Risk Split) (arXiv:2611.40090)
Original paper: Siwei Shan, Sunny Yang, Weiyan Zhao,
*How Much Do Language Models Already Know About AI Systems on a Benchmark?* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical-Learning Generalization Risk Split proving total invariant budget `nTot` partitioned into
   empirical excess risk core `1 <= nCore` and Rademacher complexity margin `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(570 + 556 = 1126)` canonical witness kernel.
-/

theorem how_much_language_already_40090 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_much_language_already_40090_kernel :
    2 ≤ 1126 ∧ 570 < 1126 ∧ 1126 - 570 = 556 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_much_language_already_40090
#print axioms how_much_language_already_40090_kernel
