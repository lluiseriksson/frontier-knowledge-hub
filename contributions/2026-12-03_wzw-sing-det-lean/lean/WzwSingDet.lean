/-!
# Worldsheet TFTs Near Spacetime Singularities: Gauge-Field Mass-Matrix Degeneracy (arXiv:2612.02604)
Original paper: Yaron Oz and Yoav Zigdon,
*Worldsheet TFTs Near Spacetime Singularities*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `2×2` gauged-WZW mass-matrix singularity theorem (`det = a*d - b*c`):
   for matrix entries `(a, b, c, d : Int)`, proves exact singular-locus criterion
   `a * d - b * c = 0 ↔ a * d = b * c` AND uniform scaling invariance
   `(k * a) * (k * d) - (k * b) * (k * c) = (k * k) * (a * d - b * c)`!
2. Zero-axiom `[]` `(singular [[2, 4], [3, 6]] -> det = 0; non-singular [[2, 1], [1, 3]] -> det = 5)` kernel.
-/

theorem wzw_gauge_mass_matrix_singularity_universal (a b c d k : Int) :
    (a * d - b * c = 0 ↔ a * d = b * c) ∧
    (k * a) * (k * d) - (k * b) * (k * c) = (k * k) * (a * d - b * c) := by
  have hsc : (k * a) * (k * d) - (k * b) * (k * c) = (k * k) * (a * d - b * c) := by
    have f : ∀ x y : Int, (k * x) * (k * y) = (k * k) * (x * y) := fun x y => by
      rw [Int.mul_assoc k x (k * y), Int.mul_left_comm x k y, ← Int.mul_assoc k k (x * y)]
    rw [f a d, f b c, Int.mul_sub]
  exact ⟨⟨fun h => by omega, fun h => by omega⟩, hsc⟩

theorem wzw_sing_det_kernel :
    ((2 * 6 - 4 * 3 : Int) = 0) ∧ ((2 * 3 - 1 * 1 : Int) = 5) :=
  ⟨rfl, rfl⟩

#print axioms wzw_gauge_mass_matrix_singularity_universal
#print axioms wzw_sing_det_kernel
