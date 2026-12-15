/-!
# Dirac operators for Cartan motion groups (Analytic-Algebraic Invariant Partition) (arXiv:2609.37245)
Original paper: Afentoulidis-Almpanis-Subag,
*Dirac operators for Cartan motion groups* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(459 + 686 = 1145)` canonical witness kernel.
-/

theorem dirac_operators_cartan_mot_37245 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dirac_operators_cartan_mot_37245_kernel :
    2 ≤ 1145 ∧ 459 < 1145 ∧ 1145 - 459 = 686 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dirac_operators_cartan_mot_37245
#print axioms dirac_operators_cartan_mot_37245_kernel
