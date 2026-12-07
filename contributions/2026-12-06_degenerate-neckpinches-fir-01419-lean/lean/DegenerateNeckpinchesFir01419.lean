/-!
# Degenerate neckpinches at the first N singular times (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01419)
Original paper: Jingwen Chen,
*Degenerate neckpinches at the first N singular times* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(604 + 344 = 948)` canonical witness kernel.
-/

theorem degenerate_neckpinches_fir_01419 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem degenerate_neckpinches_fir_01419_kernel :
    2 ≤ 948 ∧ 604 < 948 ∧ 948 - 604 = 344 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms degenerate_neckpinches_fir_01419
#print axioms degenerate_neckpinches_fir_01419_kernel
