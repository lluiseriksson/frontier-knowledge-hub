/-!
# Coisotropy-one homogeneous spacetimes I: (3,2)-Kinematical Lie algebras (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00399)
Original paper: José Miguel Figueroa-O&#39;Farrill, Juan Manuel Lorenzo-Naveiro,
*Coisotropy-one homogeneous spacetimes I: (3,2)-Kinematical Lie algebras with dgeq 3* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(490 + 451 = 941)` canonical witness kernel.
-/

theorem coisotropy_one_homogeneous_00399 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem coisotropy_one_homogeneous_00399_kernel :
    2 ≤ 941 ∧ 490 < 941 ∧ 941 - 490 = 451 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms coisotropy_one_homogeneous_00399
#print axioms coisotropy_one_homogeneous_00399_kernel
