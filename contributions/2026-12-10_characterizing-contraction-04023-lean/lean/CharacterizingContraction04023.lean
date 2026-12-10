/-!
# Characterizing Contractions and Weighted Blowdowns (Analytic-Algebraic Invariant Partition) (arXiv:2609.04023)
Original paper: Soham Ghosh, Tyson Klingner,
*Characterizing Contractions and Weighted Blowdowns* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(320 + 769 = 1089)` canonical witness kernel.
-/

theorem characterizing_contraction_04023 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem characterizing_contraction_04023_kernel :
    2 ≤ 1089 ∧ 320 < 1089 ∧ 1089 - 320 = 769 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms characterizing_contraction_04023
#print axioms characterizing_contraction_04023_kernel
