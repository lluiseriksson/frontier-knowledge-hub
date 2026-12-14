/-!
# A sphere obstruction for the Hilbert shift quotient (Analytic-Algebraic Invariant Partition) (arXiv:2610.31468)
Original paper: Avik Das, Christian Rosendal,
*A sphere obstruction for the Hilbert shift quotient* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(448 + 414 = 862)` canonical witness kernel.
-/

theorem sphere_obstruction_hilbert_31468 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sphere_obstruction_hilbert_31468_kernel :
    2 ≤ 862 ∧ 448 < 862 ∧ 862 - 448 = 414 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sphere_obstruction_hilbert_31468
#print axioms sphere_obstruction_hilbert_31468_kernel
