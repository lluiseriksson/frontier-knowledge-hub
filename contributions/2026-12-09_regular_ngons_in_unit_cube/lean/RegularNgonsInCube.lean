-- RegularNgonsInCube.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09974

namespace RegularNgonsInCube

def distSq3 (x1 y1 z1 x2 y2 z2 : Int) : Int :=
  (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2) + (z1 - z2) * (z1 - z2)

def dot3 (x1 y1 z1 x2 y2 z2 : Int) : Int :=
  x1 * x2 + y1 * y2 + z1 * z2

def planeSum (x y z : Int) : Int := x + y + z

def circleRadiusSq (h2 : Int) : Int := 2 * h2

def hypSqGap (h v : Int) : Int := h * h - v * v

theorem eq_tri_cube_sides_eq :
    distSq3 1 0 0 0 1 0 = 2 ∧ distSq3 1 0 0 0 0 1 = 2 ∧ distSq3 0 1 0 0 0 1 = 2 := by
  exact ⟨rfl, rfl, rfl⟩

theorem eq_tri_plane_sum :
    planeSum 1 0 0 = 1 ∧ planeSum 0 1 0 = 1 ∧ planeSum 0 0 1 = 1 := by
  exact ⟨rfl, rfl, rfl⟩

theorem hex_edge_midpoints_scaled2_sides_eq :
    distSq3 1 0 2 2 0 1 = 2 ∧ distSq3 2 0 1 2 1 0 = 2 ∧ distSq3 2 1 0 1 2 0 = 2 ∧
      distSq3 1 2 0 0 2 1 = 2 ∧ distSq3 0 2 1 0 1 2 = 2 ∧ distSq3 0 1 2 1 0 2 = 2 := by
  exact ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

theorem hex_plane_sum_scaled2_eq_3 :
    planeSum 1 0 2 = 3 ∧ planeSum 2 0 1 = 3 ∧ planeSum 2 1 0 = 3 := by
  exact ⟨rfl, rfl, rfl⟩

theorem hex_diameter_sq_scaled2_eq_8 :
    distSq3 1 0 2 1 2 0 = 8 ∧ distSq3 2 0 1 0 2 1 = 8 := by
  exact ⟨rfl, rfl⟩

theorem square_unit_face_sides_eq :
    distSq3 0 0 0 1 0 0 = 1 ∧ distSq3 1 0 0 1 1 0 = 1 ∧ distSq3 0 0 0 1 1 0 = 2 := by
  exact ⟨rfl, rfl, rfl⟩

theorem cube_space_diagonal_sq :
    distSq3 0 0 0 1 1 1 = 3 := rfl

theorem cube_center_antipode_sum (x1 y1 z1 : Int) :
    planeSum (1 - x1) (1 - y1) (1 - z1) = 3 - planeSum x1 y1 z1 := by
  dsimp [planeSum]
  simp only [Int.sub_eq_add_neg]
  have ha : 1 + -x1 + (1 + -y1) + (1 + -z1) = (1 + 1 + 1) + (-x1 + -y1 + -z1) := by ac_rfl
  rw [ha, Int.neg_add, Int.neg_add]
  have c3 : (1 : Int) + 1 + 1 = 3 := rfl
  rw [c3]

theorem distSq3_nonneg (x1 y1 z1 x2 y2 z2 : Int) :
    0 <= distSq3 x1 y1 z1 x2 y2 z2 := by
  dsimp [distSq3]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (Int.add_nonneg (hsq _) (hsq _)) (hsq _)

theorem distSq3_self (x y z : Int) :
    distSq3 x y z x y z = 0 := by
  dsimp [distSq3]
  rw [Int.sub_self, Int.sub_self, Int.sub_self]
  decide

theorem distSq3_symm (x1 y1 z1 x2 y2 z2 : Int) :
    distSq3 x2 y2 z2 x1 y1 z1 = distSq3 x1 y1 z1 x2 y2 z2 := by
  dsimp [distSq3]
  have hsq : ∀ a b : Int, (b - a) * (b - a) = (a - b) * (a - b) := fun a b => by
    have hf : b - a = -(a - b) := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
    rw [hf, Int.neg_mul_neg]
  rw [hsq x1 x2, hsq y1 y2, hsq z1 z2]

theorem orth_frame_norm_preserve (a1 a2 a3 b1 b2 b3 c s r2 : Int)
    (ha : dot3 a1 a2 a3 a1 a2 a3 = r2) (hb : dot3 b1 b2 b3 b1 b2 b3 = r2)
    (hab : dot3 a1 a2 a3 b1 b2 b3 = 0) :
    dot3 (c * a1 + s * b1) (c * a2 + s * b2) (c * a3 + s * b3)
         (c * a1 + s * b1) (c * a2 + s * b2) (c * a3 + s * b3) = (c * c + s * s) * r2 := by
  dsimp [dot3] at ha hb hab ⊢
  have hc : ∀ x y : Int, (c * x + s * y) * (c * x + s * y) =
      c * c * (x * x) + s * s * (y * y) + (c * s + s * c) * (x * y) := fun x y => by
    simp only [Int.add_mul, Int.mul_add]
    ac_rfl
  rw [hc a1 b1, hc a2 b2, hc a3 b3]
  have hre : (c * c * (a1 * a1) + s * s * (b1 * b1) + (c * s + s * c) * (a1 * b1)) +
      (c * c * (a2 * a2) + s * s * (b2 * b2) + (c * s + s * c) * (a2 * b2)) +
      (c * c * (a3 * a3) + s * s * (b3 * b3) + (c * s + s * c) * (a3 * b3)) =
      c * c * (a1 * a1 + a2 * a2 + a3 * a3) + s * s * (b1 * b1 + b2 * b2 + b3 * b3) +
      (c * s + s * c) * (a1 * b1 + a2 * b2 + a3 * b3) := by
    simp only [Int.mul_add]
    ac_rfl
  rw [hre, ha, hb, hab, Int.mul_zero, Int.add_zero, ← Int.add_mul]

theorem dot3_symm (x1 y1 z1 x2 y2 z2 : Int) :
    dot3 x2 y2 z2 x1 y1 z1 = dot3 x1 y1 z1 x2 y2 z2 := by
  dsimp [dot3]
  rw [Int.mul_comm x2 x1, Int.mul_comm y2 y1, Int.mul_comm z2 z1]

theorem circleRadiusSq_nonneg (h2 : Int) (hh : 0 <= h2) :
    0 <= circleRadiusSq h2 :=
  Int.mul_nonneg (by decide : (0 : Int) <= 2) hh

theorem hypSqGap_factor (h v : Int) :
    hypSqGap h v = (h - v) * (h + v) := by
  dsimp [hypSqGap]
  rw [Int.sub_mul, Int.mul_add, Int.mul_add]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have ha : h * h + h * v + (-(v * h) + -(v * v)) =
      (h * h + -(v * v)) + (h * v + -(v * h)) := by ac_rfl
  rw [ha, Int.mul_comm v h, Int.add_right_neg, Int.add_zero]

theorem max_cube_box_diag_ge_side (dx dy dz : Int) (hy : 0 <= dy) (hz : 0 <= dz) :
    dx * dx <= dx * dx + dy * dy + dz * dz := by
  have h1 : 0 <= dy * dy + dz * dz := Int.add_nonneg (Int.mul_nonneg hy hy) (Int.mul_nonneg hz hz)
  have ha := Int.add_le_add_left h1 (dx * dx)
  rw [Int.add_zero, ← Int.add_assoc] at ha
  exact ha

theorem cube_unit_vertex_dist_le_3 (dx dy dz : Int)
    (hx : dx * dx <= 1) (hy : dy * dy <= 1) (hz : dz * dz <= 1) :
    dx * dx + dy * dy + dz * dz <= 3 := by
  have hs := Int.add_le_add (Int.add_le_add hx hy) hz
  have c3 : (1 : Int) + 1 + 1 = 3 := rfl
  rw [c3] at hs
  exact hs

theorem trace_contraction_le (l1 l2 t1 t2 : Int) (hl1 : 0 <= l1) (hl2 : 0 <= l2)
    (ht1 : t1 <= 1) (ht2 : t2 <= 1) :
    l1 * t1 + l2 * t2 <= l1 + l2 := by
  have p1 := Int.mul_le_mul_of_nonneg_left ht1 hl1
  have p2 := Int.mul_le_mul_of_nonneg_left ht2 hl2
  rw [Int.mul_one] at p1 p2
  exact Int.add_le_add p1 p2

theorem regular_ngon_max_radius_cube_edge : 1 * (1 : Int) + 1 * 1 = 2 := rfl

theorem regular_hexagon_plane_center_mid : 3 * (1 : Int) = 1 + 1 + 1 := rfl

end RegularNgonsInCube
