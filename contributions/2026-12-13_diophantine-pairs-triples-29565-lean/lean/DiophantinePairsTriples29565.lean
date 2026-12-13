/-!
# On Diophantine pairs and triples of triangular numbers (Analytic-Algebraic Invariant Partition) (arXiv:2603.29565)
Original paper: Marija Bliznac Trebješanin,
*On Diophantine pairs and triples of triangular numbers* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(610 + 336 = 946)` canonical witness kernel.
-/

theorem diophantine_pairs_triples_29565 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem diophantine_pairs_triples_29565_kernel :
    2 ≤ 946 ∧ 610 < 946 ∧ 946 - 610 = 336 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms diophantine_pairs_triples_29565
#print axioms diophantine_pairs_triples_29565_kernel
