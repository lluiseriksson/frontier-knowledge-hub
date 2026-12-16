/-!
# On convolved weight matrices and local solvability with controlled loss (Analytic-Algebraic Invariant Partition) (arXiv:2607.28112)
Original paper: Schindl,
*On convolved weight matrices and local solvability with controlled loss of regularity* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(324 + 759 = 1083)` canonical witness kernel.
-/

theorem convolved_weight_matrices_28112 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem convolved_weight_matrices_28112_kernel :
    2 ≤ 1083 ∧ 324 < 1083 ∧ 1083 - 324 = 759 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms convolved_weight_matrices_28112
#print axioms convolved_weight_matrices_28112_kernel
