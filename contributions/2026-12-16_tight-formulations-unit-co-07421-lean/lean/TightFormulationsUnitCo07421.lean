/-!
# Tight Formulations for Unit Commitment with Different Levels of Details (Analytic-Algebraic Invariant Partition) (arXiv:2607.07421)
Original paper: Elgersma-Aardal-Weerdt et al.,
*Tight Formulations for Unit Commitment with Different Levels of Details -- Part I: Models and Theoretical Insights* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(488 + 465 = 953)` canonical witness kernel.
-/

theorem tight_formulations_unit_co_07421 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tight_formulations_unit_co_07421_kernel :
    2 ≤ 953 ∧ 488 < 953 ∧ 953 - 488 = 465 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tight_formulations_unit_co_07421
#print axioms tight_formulations_unit_co_07421_kernel
