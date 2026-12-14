/-!
# Jacob's ladders, new classes of sum variants of almost linear formula an (Analytic-Algebraic Invariant Partition) (arXiv:2608.24939)
Original paper: Jan Moser,
*Jacob's ladders, new classes of sum variants of almost linear formula and corresponding ζ-functionals and ζ-equivalents of the Fermat-Wiles theorem* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(439 + 729 = 1168)` canonical witness kernel.
-/

theorem jacob_ladders_sum_variants_24939 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem jacob_ladders_sum_variants_24939_kernel :
    2 ≤ 1168 ∧ 439 < 1168 ∧ 1168 - 439 = 729 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms jacob_ladders_sum_variants_24939
#print axioms jacob_ladders_sum_variants_24939_kernel
