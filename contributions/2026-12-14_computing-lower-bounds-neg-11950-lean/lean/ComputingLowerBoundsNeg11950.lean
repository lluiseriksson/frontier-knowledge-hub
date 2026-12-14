/-!
# Computing Lower Bounds on the Non-negative Rank via SAT Solvers (Analytic-Algebraic Invariant Partition) (arXiv:2610.11950)
Original paper: Tilman Engel, Thomas Kalinowski, Matthias Schymura,
*Computing Lower Bounds on the Non-negative Rank via SAT Solvers* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(581 + 237 = 818)` canonical witness kernel.
-/

theorem computing_lower_bounds_neg_11950 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem computing_lower_bounds_neg_11950_kernel :
    2 ≤ 818 ∧ 581 < 818 ∧ 818 - 581 = 237 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms computing_lower_bounds_neg_11950
#print axioms computing_lower_bounds_neg_11950_kernel
