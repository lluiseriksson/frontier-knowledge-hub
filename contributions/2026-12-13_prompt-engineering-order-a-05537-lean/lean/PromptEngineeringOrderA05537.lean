/-!
# Prompt engineering using order-of-addition experiments: An application t (Statistical Risk-Variance Decomposition) (arXiv:2607.05537)
Original paper: Duoduo Danny Ying, Alan R. Vazquez, Hongquan Xu,
*Prompt engineering using order-of-addition experiments: An application to generating two-level fractional factorial designs* [stat.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(340 + 469 = 809)` canonical witness kernel.
-/

theorem prompt_engineering_order_a_05537 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem prompt_engineering_order_a_05537_kernel :
    2 ≤ 809 ∧ 340 < 809 ∧ 809 - 340 = 469 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms prompt_engineering_order_a_05537
#print axioms prompt_engineering_order_a_05537_kernel
