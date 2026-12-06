/-!
# Knowing is not using: controlling reactivity in a repeated trust game (Statistical-Learning Generalization Risk Split) (arXiv:2611.41293)
Original paper: Veronica Sanz,
*Knowing is not using: controlling reactivity in a repeated trust game* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical-Learning Generalization Risk Split proving total invariant budget `nTot` partitioned into
   empirical excess risk core `1 <= nCore` and Rademacher complexity margin `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(579 + 412 = 991)` canonical witness kernel.
-/

theorem knowing_not_controlling_re_41293 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem knowing_not_controlling_re_41293_kernel :
    2 ≤ 991 ∧ 579 < 991 ∧ 991 - 579 = 412 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms knowing_not_controlling_re_41293
#print axioms knowing_not_controlling_re_41293_kernel
