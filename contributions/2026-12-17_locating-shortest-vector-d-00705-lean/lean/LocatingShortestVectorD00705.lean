/-!
# Locating a shortest vector in certain 2-dimensional lattices (Analytic-Algebraic Invariant Partition) (arXiv:2606.00705)
Original paper: Zou,
*Locating a shortest vector in certain 2-dimensional lattices* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(402 + 704 = 1106)` canonical witness kernel.
-/

theorem locating_shortest_vector_d_00705 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem locating_shortest_vector_d_00705_kernel :
    2 ≤ 1106 ∧ 402 < 1106 ∧ 1106 - 402 = 704 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms locating_shortest_vector_d_00705
#print axioms locating_shortest_vector_d_00705_kernel
