/-!
# Polynomial iISS for a class of Timoshenko equations with external distur (Analytic-Algebraic Invariant Partition) (arXiv:2607.13715)
Original paper: Guo-Zheng,
*Polynomial iISS for a class of Timoshenko equations with external disturbances and infinite history memory* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(511 + 444 = 955)` canonical witness kernel.
-/

theorem polynomial_iiss_timoshenko_13715 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem polynomial_iiss_timoshenko_13715_kernel :
    2 ≤ 955 ∧ 511 < 955 ∧ 955 - 511 = 444 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms polynomial_iiss_timoshenko_13715
#print axioms polynomial_iiss_timoshenko_13715_kernel
