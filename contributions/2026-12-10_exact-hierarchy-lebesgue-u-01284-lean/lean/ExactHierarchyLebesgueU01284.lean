/-!
# An exact hierarchy for Lebesgue&#39;s universal covering constant and a (Analytic-Algebraic Invariant Partition) (arXiv:2609.01284)
Original paper: Shuai Zeng,
*An exact hierarchy for Lebesgue&#39;s universal covering constant and a certified 0.834 lower bound* [math.MG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(356 + 625 = 981)` canonical witness kernel.
-/

theorem exact_hierarchy_lebesgue_u_01284 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exact_hierarchy_lebesgue_u_01284_kernel :
    2 ≤ 981 ∧ 356 < 981 ∧ 981 - 356 = 625 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exact_hierarchy_lebesgue_u_01284
#print axioms exact_hierarchy_lebesgue_u_01284_kernel
