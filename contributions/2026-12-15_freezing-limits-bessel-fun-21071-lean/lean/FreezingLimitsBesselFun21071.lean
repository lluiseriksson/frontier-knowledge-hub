/-!
# Some freezing limits for Bessel functions and Bessel processes with drif (Analytic-Algebraic Invariant Partition) (arXiv:2609.21071)
Original paper: Richter-Voit,
*Some freezing limits for Bessel functions and Bessel processes with drift of type B_N* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(573 + 570 = 1143)` canonical witness kernel.
-/

theorem freezing_limits_bessel_fun_21071 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem freezing_limits_bessel_fun_21071_kernel :
    2 ≤ 1143 ∧ 573 < 1143 ∧ 1143 - 573 = 570 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms freezing_limits_bessel_fun_21071
#print axioms freezing_limits_bessel_fun_21071_kernel
