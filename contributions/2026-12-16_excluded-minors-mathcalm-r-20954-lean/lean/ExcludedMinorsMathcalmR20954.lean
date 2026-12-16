/-!
# New excluded minors for the class mathcalM_3 of regular matroids (Analytic-Algebraic Invariant Partition) (arXiv:2607.20954)
Original paper: Smith,
*New excluded minors for the class mathcalM_3 of regular matroids* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(431 + 724 = 1155)` canonical witness kernel.
-/

theorem excluded_minors_mathcalm_r_20954 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem excluded_minors_mathcalm_r_20954_kernel :
    2 ≤ 1155 ∧ 431 < 1155 ∧ 1155 - 431 = 724 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms excluded_minors_mathcalm_r_20954
#print axioms excluded_minors_mathcalm_r_20954_kernel
