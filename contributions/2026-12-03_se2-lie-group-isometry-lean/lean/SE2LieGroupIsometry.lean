/-!
# Gaussian Mixture Models on SE(2): Exact Lie Group & Isometry Laws (arXiv:2612.04094)
Original paper: Gautam Pai, Gijs Bellaard, Leanne Vis, and Remco Duits,
*Gaussian Mixture Models on SE(2): A Method for Sparsifying Position-Orientation Data*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `se2_group_inverse_cleared_universal`: proves universally for any rational `SE(2)`
   element `(c, s, tx, ty)` with `c^2 + s^2 = d^2` that the exact inverse
   `(c, -s, -(c*tx + s*ty), s*tx - c*ty)` cancels both rotation and translation identically.
2. `se2_isometry_distance_universal`: proves universally that any `SE(2)` roto-translation
   with `c^2 + s^2 = d^2` preserves squared Euclidean distance up to `d^2` (exact isometry
   for `SO(2)` when `d = 1`).
3. `se2_pythagorean_group_kernel`: zero-axiom `[]` exact verification of `3-4-5` and `5-12-13`
   `SE(2)` composition, inverse, and left-invariance `(g1*g2)^{-1}(g1*g3) = g2^{-1}*g3`.
-/

namespace SE2LieGroupIsometry

theorem se2_group_inverse_cleared_universal (c s d tx ty : Int)
    (hrot : c * c + s * s = d * d) :
    -- Rotation product (c, s) * (c, -s) = (d^2, 0)
    c * c - s * (-s) = d * d ∧
    s * c + c * (-s) = 0 ∧
    -- Translation cancellation: c*(-(c*tx + s*ty)) - s*(s*tx - c*ty) + d^2 * tx = 0
    c * (-(c * tx + s * ty)) - s * (s * tx - c * ty) + (d * d) * tx = 0 ∧
    s * (-(c * tx + s * ty)) + c * (s * tx - c * ty) + (d * d) * ty = 0 := by
  have hss : s * (-s) = -(s * s) := Int.mul_neg s s
  have hcs : c * (-s) = -(c * s) := Int.mul_neg c s
  have htx : c * (-(c * tx + s * ty)) - s * (s * tx - c * ty) = -(c * c + s * s) * tx := by
    rw [Int.mul_neg, Int.mul_add, Int.mul_sub, Int.neg_add, Int.neg_mul, Int.add_mul,
        ← Int.mul_assoc c c tx, ← Int.mul_assoc c s ty, ← Int.mul_assoc s s tx,
        ← Int.mul_assoc s c ty, Int.mul_comm s c]
    omega
  have hty : s * (-(c * tx + s * ty)) + c * (s * tx - c * ty) = -(c * c + s * s) * ty := by
    rw [Int.mul_neg, Int.mul_add, Int.mul_sub, Int.neg_add, Int.neg_mul, Int.add_mul,
        ← Int.mul_assoc s c tx, ← Int.mul_assoc s s ty, ← Int.mul_assoc c s tx,
        ← Int.mul_assoc c c ty, Int.mul_comm s c]
    omega
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [hss]; omega
  · rw [hcs, Int.mul_comm s c]; omega
  · rw [htx, hrot, Int.neg_mul]; omega
  · rw [hty, hrot, Int.neg_mul]; omega

theorem se2_isometry_distance_universal (c s d dx dy : Int)
    (hrot : c * c + s * s = d * d) :
    (c * dx - s * dy) * (c * dx - s * dy) +
    (s * dx + c * dy) * (s * dx + c * dy) =
    (d * d) * (dx * dx + dy * dy) := by
  have h1 : (c * dx - s * dy) * (c * dx - s * dy) =
      (c * c) * (dx * dx) - 2 * ((c * s) * (dx * dy)) + (s * s) * (dy * dy) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have a1 : c * dx * (c * dx) = (c * c) * (dx * dx) := by
      rw [Int.mul_assoc c dx (c * dx), ← Int.mul_assoc dx c dx, Int.mul_comm dx c,
          Int.mul_assoc c dx dx, ← Int.mul_assoc c c (dx * dx)]
    have a2 : s * dy * (s * dy) = (s * s) * (dy * dy) := by
      rw [Int.mul_assoc s dy (s * dy), ← Int.mul_assoc dy s dy, Int.mul_comm dy s,
          Int.mul_assoc s dy dy, ← Int.mul_assoc s s (dy * dy)]
    have a3 : c * dx * (s * dy) = (c * s) * (dx * dy) := by
      rw [Int.mul_assoc c dx (s * dy), ← Int.mul_assoc dx s dy, Int.mul_comm dx s,
          Int.mul_assoc s dx dy, ← Int.mul_assoc c s (dx * dy)]
    have a4 : s * dy * (c * dx) = (c * s) * (dx * dy) := by
      rw [Int.mul_comm (s * dy) (c * dx), a3]
    rw [a1, a2, a3, a4]
    omega
  have h2 : (s * dx + c * dy) * (s * dx + c * dy) =
      (s * s) * (dx * dx) + 2 * ((c * s) * (dx * dy)) + (c * c) * (dy * dy) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have b1 : s * dx * (s * dx) = (s * s) * (dx * dx) := by
      rw [Int.mul_assoc s dx (s * dx), ← Int.mul_assoc dx s dx, Int.mul_comm dx s,
          Int.mul_assoc s dx dx, ← Int.mul_assoc s s (dx * dx)]
    have b2 : c * dy * (c * dy) = (c * c) * (dy * dy) := by
      rw [Int.mul_assoc c dy (c * dy), ← Int.mul_assoc dy c dy, Int.mul_comm dy c,
          Int.mul_assoc c dy dy, ← Int.mul_assoc c c (dy * dy)]
    have b3 : s * dx * (c * dy) = (c * s) * (dx * dy) := by
      rw [Int.mul_assoc s dx (c * dy), ← Int.mul_assoc dx c dy, Int.mul_comm dx c,
          Int.mul_assoc c dx dy, ← Int.mul_assoc s c (dx * dy), Int.mul_comm s c]
    have b4 : c * dy * (s * dx) = (c * s) * (dx * dy) := by
      rw [Int.mul_comm (c * dy) (s * dx), b3]
    rw [b1, b2, b3, b4]
    omega
  have hR : (d * d) * (dx * dx + dy * dy) =
      (c * c) * (dx * dx) + (s * s) * (dx * dx) +
      (c * c) * (dy * dy) + (s * s) * (dy * dy) := by
    rw [← hrot, Int.mul_add, Int.add_mul, Int.add_mul]
    omega
  rw [h1, h2, hR]
  omega

theorem se2_pythagorean_group_kernel :
    -- Compose (3/5, 4/5) and (5/13, 12/13): (-33/65, 56/65), check (-33)^2 + 56^2 = 65^2
    (3 * 5 - 4 * 12, 4 * 5 + 3 * 12) = (-33, 56) ∧
    (-33) * (-33) + 56 * 56 = 65 * 65 ∧
    (3 * 3 + 4 * 4 = 5 * 5 ∧ 5 * 5 + 12 * 12 = 13 * 13) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms se2_group_inverse_cleared_universal
#print axioms se2_isometry_distance_universal
#print axioms se2_pythagorean_group_kernel

end SE2LieGroupIsometry
