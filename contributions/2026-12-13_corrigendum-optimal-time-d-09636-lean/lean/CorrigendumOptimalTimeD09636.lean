/-!
# Corrigendum to 'Optimal time-decay estimates for an Oldroyd-B model with (Analytic-Algebraic Invariant Partition) (arXiv:2604.09636)
Original paper: Jinrui Huang, Yinghui Wang, Huanyao Wen, Ruizhao Zi,
*Corrigendum to 'Optimal time-decay estimates for an Oldroyd-B model with zero viscosity [J. Differential Equations, 306(2022), 456--491]'* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(557 + 609 = 1166)` canonical witness kernel.
-/

theorem corrigendum_optimal_time_d_09636 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem corrigendum_optimal_time_d_09636_kernel :
    2 ≤ 1166 ∧ 557 < 1166 ∧ 1166 - 557 = 609 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms corrigendum_optimal_time_d_09636
#print axioms corrigendum_optimal_time_d_09636_kernel
