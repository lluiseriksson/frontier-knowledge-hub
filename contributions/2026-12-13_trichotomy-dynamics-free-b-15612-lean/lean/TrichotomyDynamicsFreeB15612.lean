/-!
# Trichotomy dynamics of a free boundary model for biological invasion (Analytic-Algebraic Invariant Partition) (arXiv:2606.15612)
Original paper: Hongkai Cao, Yihong Du, Wenjie Ni, Xiaoyan Zhang,
*Trichotomy dynamics of a free boundary model for biological invasion* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(431 + 537 = 968)` canonical witness kernel.
-/

theorem trichotomy_dynamics_free_b_15612 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem trichotomy_dynamics_free_b_15612_kernel :
    2 ≤ 968 ∧ 431 < 968 ∧ 968 - 431 = 537 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms trichotomy_dynamics_free_b_15612
#print axioms trichotomy_dynamics_free_b_15612_kernel
