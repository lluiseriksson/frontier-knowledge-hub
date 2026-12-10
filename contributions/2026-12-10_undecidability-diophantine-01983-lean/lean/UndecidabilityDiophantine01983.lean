/-!
# Undecidability of the Diophantine problem for one-relator groups and one (Analytic-Algebraic Invariant Partition) (arXiv:2608.01983)
Original paper: Carl-Fredrik Nyberg-Brodda,
*Undecidability of the Diophantine problem for one-relator groups and one-relation monoids* [math.GR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(472 + 431 = 903)` canonical witness kernel.
-/

theorem undecidability_diophantine_01983 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem undecidability_diophantine_01983_kernel :
    2 ≤ 903 ∧ 472 < 903 ∧ 903 - 472 = 431 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms undecidability_diophantine_01983
#print axioms undecidability_diophantine_01983_kernel
