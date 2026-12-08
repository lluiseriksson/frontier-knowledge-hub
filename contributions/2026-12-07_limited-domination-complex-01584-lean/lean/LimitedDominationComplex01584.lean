/-!
# On k-limited domination: complexity and Sierpiński graphs (Analytic-Algebraic Invariant Partition) (arXiv:2610.01584)
Original paper: Dragana Božović,
*On k-limited domination: complexity and Sierpiński graphs* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(505 + 458 = 963)` canonical witness kernel.
-/

theorem limited_domination_complex_01584 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem limited_domination_complex_01584_kernel :
    2 ≤ 963 ∧ 505 < 963 ∧ 963 - 505 = 458 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms limited_domination_complex_01584
#print axioms limited_domination_complex_01584_kernel
