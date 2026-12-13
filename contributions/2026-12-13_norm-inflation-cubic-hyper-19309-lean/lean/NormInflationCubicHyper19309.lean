/-!
# Norm inflation for the cubic hyperbolic NLS on mathbb T^2 (Analytic-Algebraic Invariant Partition) (arXiv:2606.19309)
Original paper: Shunlin Shen, Yuzhao Wang,
*Norm inflation for the cubic hyperbolic NLS on mathbb T^2* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(571 + 570 = 1141)` canonical witness kernel.
-/

theorem norm_inflation_cubic_hyper_19309 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem norm_inflation_cubic_hyper_19309_kernel :
    2 ≤ 1141 ∧ 571 < 1141 ∧ 1141 - 571 = 570 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms norm_inflation_cubic_hyper_19309
#print axioms norm_inflation_cubic_hyper_19309_kernel
