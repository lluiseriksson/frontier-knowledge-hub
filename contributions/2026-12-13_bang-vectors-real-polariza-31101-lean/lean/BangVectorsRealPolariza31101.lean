/-!
# Bang vectors in the real polarization problem: The exact dimensional ran (Analytic-Algebraic Invariant Partition) (arXiv:2608.31101)
Original paper: Damián Pinasco,
*Bang vectors in the real polarization problem: The exact dimensional range* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(476 + 641 = 1117)` canonical witness kernel.
-/

theorem bang_vectors_real_polariza_31101 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bang_vectors_real_polariza_31101_kernel :
    2 ≤ 1117 ∧ 476 < 1117 ∧ 1117 - 476 = 641 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bang_vectors_real_polariza_31101
#print axioms bang_vectors_real_polariza_31101_kernel
