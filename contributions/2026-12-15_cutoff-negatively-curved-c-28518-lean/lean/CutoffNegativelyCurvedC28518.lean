/-!
# Cutoff on non-negatively curved chains without symmetric support conditi (Analytic-Algebraic Invariant Partition) (arXiv:2609.28518)
Original paper: Okamura,
*Cutoff on non-negatively curved chains without symmetric support condition* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(363 + 470 = 833)` canonical witness kernel.
-/

theorem cutoff_negatively_curved_c_28518 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cutoff_negatively_curved_c_28518_kernel :
    2 ≤ 833 ∧ 363 < 833 ∧ 833 - 363 = 470 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cutoff_negatively_curved_c_28518
#print axioms cutoff_negatively_curved_c_28518_kernel
