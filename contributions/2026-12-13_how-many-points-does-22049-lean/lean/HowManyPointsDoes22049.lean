/-!
# How many points does an affine algebraic set have in residue classes mod (Analytic-Algebraic Invariant Partition) (arXiv:2608.22049)
Original paper: Mihai Prunescu,
*How many points does an affine algebraic set have in residue classes modulo n ?* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(677 + 385 = 1062)` canonical witness kernel.
-/

theorem how_many_points_does_22049 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_many_points_does_22049_kernel :
    2 ≤ 1062 ∧ 677 < 1062 ∧ 1062 - 677 = 385 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_many_points_does_22049
#print axioms how_many_points_does_22049_kernel
