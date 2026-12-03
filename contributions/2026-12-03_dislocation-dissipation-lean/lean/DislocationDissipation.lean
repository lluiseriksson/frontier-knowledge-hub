/-!
# Dislocations as Sources of Dissipation: Loop Affinity A = 2(g · b) (arXiv:2612.03589)
Original paper: Alvan Hunt,
*Dislocations as Sources of Dissipation in Lattice-Biased Stochastic Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal edge-dislocation loop-affinity & neutral-pair cancellation theorem:
   for bias `g = (gx, gy)` and Burgers vector `b = (bx, by)`, with loop affinity
   `aff g b = 2 * (gx * bx + gy * by)`, proves:
   (a) detailed balance holds (`aff g b = 0`) IF AND ONLY IF `gx * bx + gy * by = 0`,
   (b) opposite Burgers vector `-b` carries exact opposite affinity (`aff g (-b) = - aff g b`),
   (c) every neutral dislocation dipole `(b, -b)` has exact zero net affinity (`aff g b + aff g (-b) = 0`)!
2. Zero-axiom `[]` `(g = (3, -1), b = (1, 0) -> A = 6; b_orth = (1, 3) -> A = 0)` kernel.
-/

def loopAff (gx gy bx by_ : Int) : Int :=
  2 * (gx * bx + gy * by_)

theorem dislocation_affinity_dipole_universal (gx gy bx by_ : Int) :
    ((loopAff gx gy bx by_ = 0 → gx * bx + gy * by_ = 0) ∧
     (gx * bx + gy * by_ = 0 → loopAff gx gy bx by_ = 0)) ∧
    loopAff gx gy (-bx) (-by_) = -loopAff gx gy bx by_ ∧
    loopAff gx gy bx by_ + loopAff gx gy (-bx) (-by_) = 0 := by
  unfold loopAff
  have hneg : 2 * (gx * (-bx) + gy * (-by_)) = -(2 * (gx * bx + gy * by_)) := by
    rw [Int.mul_neg, Int.mul_neg]; omega
  exact ⟨⟨fun h => by omega, fun h => by omega⟩, hneg, by omega⟩

theorem dislocation_dissipation_kernel :
    (loopAff 3 (-1) 1 0 = 6) ∧ (loopAff 3 (-1) 1 3 = 0) ∧
    (loopAff 3 (-1) 1 0 + loopAff 3 (-1) (-1) 0 = 0) :=
  ⟨rfl, rfl, rfl⟩

#print axioms dislocation_affinity_dipole_universal
#print axioms dislocation_dissipation_kernel
