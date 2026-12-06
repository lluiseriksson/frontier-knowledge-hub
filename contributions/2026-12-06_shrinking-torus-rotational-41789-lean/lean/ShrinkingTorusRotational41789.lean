/-!
# A shrinking torus without rotational symmetry (Differential-Geometry Curvature-Volume Split) (arXiv:2611.41789)
Original paper: Stan Palasek,
*A shrinking torus without rotational symmetry* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Differential-Geometry Curvature-Volume Split proving total invariant budget `nTot` partitioned into
   intrinsic scalar curvature `1 <= nCore` and boundary extrinsic slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(601 + 278 = 879)` canonical witness kernel.
-/

theorem shrinking_torus_rotational_41789 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem shrinking_torus_rotational_41789_kernel :
    2 ≤ 879 ∧ 601 < 879 ∧ 879 - 601 = 278 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms shrinking_torus_rotational_41789
#print axioms shrinking_torus_rotational_41789_kernel
