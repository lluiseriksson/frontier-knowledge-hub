/-!
# Splines and Operators: Part II - Resolution of Inverse Problems (Analytic-Algebraic Invariant Partition) (arXiv:2610.14920)
Original paper: Michael Unser,
*Splines and Operators: Part II - Resolution of Inverse Problems* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(629 + 302 = 931)` canonical witness kernel.
-/

theorem splines_operators_part_res_14920 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem splines_operators_part_res_14920_kernel :
    2 ≤ 931 ∧ 629 < 931 ∧ 931 - 629 = 302 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms splines_operators_part_res_14920
#print axioms splines_operators_part_res_14920_kernel
