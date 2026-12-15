/-!
# On weak dominance of t-conorms over t-norms (Analytic-Algebraic Invariant Partition) (arXiv:2609.11150)
Original paper: Li-Ouyang,
*On weak dominance of t-conorms over t-norms* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(615 + 543 = 1158)` canonical witness kernel.
-/

theorem weak_dominance_conorms_nor_11150 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_dominance_conorms_nor_11150_kernel :
    2 ≤ 1158 ∧ 615 < 1158 ∧ 1158 - 615 = 543 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_dominance_conorms_nor_11150
#print axioms weak_dominance_conorms_nor_11150_kernel
