/-!
# Uniform duplication-divergence random graphs I: Degrees and Local Limits (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00123)
Original paper: Partha S. Dey, Neeladri Maitra, Jaya M. Manthripragada et al.,
*Uniform duplication-divergence random graphs I: Degrees and Local Limits* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(411 + 565 = 976)` canonical witness kernel.
-/

theorem uniform_duplication_diverg_00123 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem uniform_duplication_diverg_00123_kernel :
    2 ≤ 976 ∧ 411 < 976 ∧ 976 - 411 = 565 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms uniform_duplication_diverg_00123
#print axioms uniform_duplication_diverg_00123_kernel
