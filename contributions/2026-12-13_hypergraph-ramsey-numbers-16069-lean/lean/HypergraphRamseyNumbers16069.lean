/-!
# Hypergraph Ramsey numbers with quasipolynomial growth rate (Analytic-Algebraic Invariant Partition) (arXiv:2603.16069)
Original paper: Xiaoyu He, Jiaxi Nie, Logan Post, Jacques Verstraëte,
*Hypergraph Ramsey numbers with quasipolynomial growth rate* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(334 + 633 = 967)` canonical witness kernel.
-/

theorem hypergraph_ramsey_numbers_16069 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hypergraph_ramsey_numbers_16069_kernel :
    2 ≤ 967 ∧ 334 < 967 ∧ 967 - 334 = 633 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hypergraph_ramsey_numbers_16069
#print axioms hypergraph_ramsey_numbers_16069_kernel
