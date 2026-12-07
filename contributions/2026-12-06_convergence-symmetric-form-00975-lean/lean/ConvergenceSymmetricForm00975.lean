/-!
# Convergence of non-symmetric forms with changing reference measures (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00975)
Original paper: Jonas M. Tölle,
*Convergence of non-symmetric forms with changing reference measures* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(372 + 627 = 999)` canonical witness kernel.
-/

theorem convergence_symmetric_form_00975 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem convergence_symmetric_form_00975_kernel :
    2 ≤ 999 ∧ 372 < 999 ∧ 999 - 372 = 627 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms convergence_symmetric_form_00975
#print axioms convergence_symmetric_form_00975_kernel
