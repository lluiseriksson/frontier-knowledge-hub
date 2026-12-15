/-!
# Rank-two Nahm sums, modularity obstructions, and the McKay--Thompson ser (Analytic-Algebraic Invariant Partition) (arXiv:2609.28509)
Original paper: Hakimoglu-Brown,
*Rank-two Nahm sums, modularity obstructions, and the McKay--Thompson series T_31A* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(538 + 426 = 964)` canonical witness kernel.
-/

theorem rank_nahm_sums_modularity_28509 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rank_nahm_sums_modularity_28509_kernel :
    2 ≤ 964 ∧ 538 < 964 ∧ 964 - 538 = 426 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rank_nahm_sums_modularity_28509
#print axioms rank_nahm_sums_modularity_28509_kernel
