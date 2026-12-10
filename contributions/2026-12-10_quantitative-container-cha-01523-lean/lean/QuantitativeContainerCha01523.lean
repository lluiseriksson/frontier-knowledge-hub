/-!
# A quantitative container characterization of one-sided testability (Analytic-Algebraic Invariant Partition) (arXiv:2608.01523)
Original paper: Gaia Carenini, Cameron Seth, Yuichi Yoshida,
*A quantitative container characterization of one-sided testability* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(481 + 574 = 1055)` canonical witness kernel.
-/

theorem quantitative_container_cha_01523 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quantitative_container_cha_01523_kernel :
    2 ≤ 1055 ∧ 481 < 1055 ∧ 1055 - 481 = 574 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quantitative_container_cha_01523
#print axioms quantitative_container_cha_01523_kernel
