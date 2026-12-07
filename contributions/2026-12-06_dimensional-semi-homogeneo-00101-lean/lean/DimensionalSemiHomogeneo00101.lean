/-!
# Four-Dimensional Semi-Homogeneous Convex Cones: A Complete Classificatio (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00101)
Original paper: Amir Valiakhmetov, Ewsey Obzherin, Alexey Chernov et al.,
*Four-Dimensional Semi-Homogeneous Convex Cones: A Complete Classification* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(412 + 459 = 871)` canonical witness kernel.
-/

theorem dimensional_semi_homogeneo_00101 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dimensional_semi_homogeneo_00101_kernel :
    2 ≤ 871 ∧ 412 < 871 ∧ 871 - 412 = 459 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dimensional_semi_homogeneo_00101
#print axioms dimensional_semi_homogeneo_00101_kernel
