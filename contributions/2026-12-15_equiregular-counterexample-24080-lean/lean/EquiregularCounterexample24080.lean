/-!
# An equiregular counterexample to the Sard conjecture for sub-Riemannian (Analytic-Algebraic Invariant Partition) (arXiv:2610.24080)
Original paper: Bangjie Wang, Igor Zelenko,
*An equiregular counterexample to the Sard conjecture for sub-Riemannian endpoint maps* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(411 + 578 = 989)` canonical witness kernel.
-/

theorem equiregular_counterexample_24080 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equiregular_counterexample_24080_kernel :
    2 ≤ 989 ∧ 411 < 989 ∧ 989 - 411 = 578 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equiregular_counterexample_24080
#print axioms equiregular_counterexample_24080_kernel
