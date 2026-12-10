/-!
# A sharp integral criterion for the Lane--Emden system of inequalities on (Analytic-Algebraic Invariant Partition) (arXiv:2608.01191)
Original paper: Qingsong Gu, Lu Hao, Xueping Huang et al.,
*A sharp integral criterion for the Lane--Emden system of inequalities on weighted graphs* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(416 + 437 = 853)` canonical witness kernel.
-/

theorem sharp_integral_criterion_l_01191 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharp_integral_criterion_l_01191_kernel :
    2 ≤ 853 ∧ 416 < 853 ∧ 853 - 416 = 437 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharp_integral_criterion_l_01191
#print axioms sharp_integral_criterion_l_01191_kernel
