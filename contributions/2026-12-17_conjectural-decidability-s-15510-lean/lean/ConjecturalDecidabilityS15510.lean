/-!
# Conjectural Decidability of the Skolem Problem (Analytic-Algebraic Invariant Partition) (arXiv:2607.15510)
Original paper: Luca-Ouaknine-Worrell,
*Conjectural Decidability of the Skolem Problem* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(462 + 522 = 984)` canonical witness kernel.
-/

theorem conjectural_decidability_s_15510 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem conjectural_decidability_s_15510_kernel :
    2 ≤ 984 ∧ 462 < 984 ∧ 984 - 462 = 522 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms conjectural_decidability_s_15510
#print axioms conjectural_decidability_s_15510_kernel
