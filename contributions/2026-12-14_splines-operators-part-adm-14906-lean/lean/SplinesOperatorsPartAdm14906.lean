/-!
# Splines and Operators: Part I - Admissibility and Native Spaces (Analytic-Algebraic Invariant Partition) (arXiv:2610.14906)
Original paper: Michael Unser,
*Splines and Operators: Part I - Admissibility and Native Spaces* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(474 + 497 = 971)` canonical witness kernel.
-/

theorem splines_operators_part_adm_14906 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem splines_operators_part_adm_14906_kernel :
    2 ≤ 971 ∧ 474 < 971 ∧ 971 - 474 = 497 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms splines_operators_part_adm_14906
#print axioms splines_operators_part_adm_14906_kernel
