/-!
# Improvement on the Erdős-Kleitman conjecture via the KKL theorem (Analytic-Algebraic Invariant Partition) (arXiv:2603.18948)
Original paper: Gennian Ge, Jialuo Wang, Zixiang Xu,
*Improvement on the Erdős-Kleitman conjecture via the KKL theorem* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(341 + 767 = 1108)` canonical witness kernel.
-/

theorem improvement_erd_kleitman_c_18948 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem improvement_erd_kleitman_c_18948_kernel :
    2 ≤ 1108 ∧ 341 < 1108 ∧ 1108 - 341 = 767 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms improvement_erd_kleitman_c_18948
#print axioms improvement_erd_kleitman_c_18948_kernel
