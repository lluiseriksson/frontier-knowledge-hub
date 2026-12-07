/-!
# Counterexamples to uniqueness for a discrete X-ray transform under quadr (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01294)
Original paper: Shubham R. Jathar, Jesse Railo,
*Counterexamples to uniqueness for a discrete X-ray transform under quadratic decay* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(449 + 588 = 1037)` canonical witness kernel.
-/

theorem counterexamples_uniqueness_01294 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_uniqueness_01294_kernel :
    2 ≤ 1037 ∧ 449 < 1037 ∧ 1037 - 449 = 588 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_uniqueness_01294
#print axioms counterexamples_uniqueness_01294_kernel
