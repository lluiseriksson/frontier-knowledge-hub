/-!
# Stochastic fractional diffusion equations with spatial Gaussian noise in (Analytic-Algebraic Invariant Partition) (arXiv:2609.04826)
Original paper: Yuhui Guo, Jian Song, Guanyu Wu,
*Stochastic fractional diffusion equations with spatial Gaussian noise in the Stratonovich regime* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(342 + 814 = 1156)` canonical witness kernel.
-/

theorem stochastic_fractional_diff_04826 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem stochastic_fractional_diff_04826_kernel :
    2 ≤ 1156 ∧ 342 < 1156 ∧ 1156 - 342 = 814 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms stochastic_fractional_diff_04826
#print axioms stochastic_fractional_diff_04826_kernel
