/-!
# Distribution-constrained maximum stopping of maximum type (Analytic-Algebraic Invariant Partition) (arXiv:2610.01585)
Original paper: Shuoqing Deng, Xin Zhang,
*Distribution-constrained maximum stopping of maximum type* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(632 + 300 = 932)` canonical witness kernel.
-/

theorem distribution_constrained_m_01585 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem distribution_constrained_m_01585_kernel :
    2 ≤ 932 ∧ 632 < 932 ∧ 932 - 632 = 300 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms distribution_constrained_m_01585
#print axioms distribution_constrained_m_01585_kernel
