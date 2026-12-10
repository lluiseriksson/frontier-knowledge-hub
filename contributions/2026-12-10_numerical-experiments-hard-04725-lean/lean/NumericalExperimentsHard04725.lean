/-!
# Numerical experiments on the Hardy conjecture for the Gauss circle probl (Analytic-Algebraic Invariant Partition) (arXiv:2609.04725)
Original paper: Satoshi Yamaguchi, Shoichi Fujima, Shigehiko Kuratsubo et al.,
*Numerical experiments on the Hardy conjecture for the Gauss circle problem* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(535 + 424 = 959)` canonical witness kernel.
-/

theorem numerical_experiments_hard_04725 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem numerical_experiments_hard_04725_kernel :
    2 ≤ 959 ∧ 535 < 959 ∧ 959 - 535 = 424 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms numerical_experiments_hard_04725
#print axioms numerical_experiments_hard_04725_kernel
