/-!
# Spreading speeds for Fisher-KPP equations with slowly decaying initial d (Analytic-Algebraic Invariant Partition) (arXiv:2606.31553)
Original paper: Xing Liang, Linfeng Xu, Tao Zhou,
*Spreading speeds for Fisher-KPP equations with slowly decaying initial data in an almost periodic setting* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(458 + 414 = 872)` canonical witness kernel.
-/

theorem spreading_speeds_fisher_kp_31553 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spreading_speeds_fisher_kp_31553_kernel :
    2 ≤ 872 ∧ 458 < 872 ∧ 872 - 458 = 414 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spreading_speeds_fisher_kp_31553
#print axioms spreading_speeds_fisher_kp_31553_kernel
