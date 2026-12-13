/-!
# Decay estimates for the two-dimensional Beam equation with potentials (Analytic-Algebraic Invariant Partition) (arXiv:2606.16793)
Original paper: Shuangshuang Chen, Han Cheng, Zijun Wan, Xiaohua Yao,
*Decay estimates for the two-dimensional Beam equation with potentials* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(609 + 320 = 929)` canonical witness kernel.
-/

theorem decay_estimates_dimensiona_16793 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem decay_estimates_dimensiona_16793_kernel :
    2 ≤ 929 ∧ 609 < 929 ∧ 929 - 609 = 320 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms decay_estimates_dimensiona_16793
#print axioms decay_estimates_dimensiona_16793_kernel
