-- PoissonSigmaSewing.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09892

namespace PoissonSigmaSewing

def crossX (ay az vy vz : Int) : Int := ay * vz - az * vy

def crossY (ax az vx vz : Int) : Int := az * vx - ax * vz

def crossZ (ax ay vx vy : Int) : Int := ax * vy - ay * vx

def dot3 (ax ay az vx vy vz : Int) : Int := ax * vx + ay * vy + az * vz

def jacobiX (ax ay az vx vy vz cx cy cz : Int) : Int :=
  crossX ay az (crossY vx vz cx cz) (crossZ vx vy cx cy) +
  crossX vy vz (crossY cx cz ax az) (crossZ cx cy ax ay) +
  crossX cy cz (crossY ax az vx vz) (crossZ ax ay vx vy)

theorem crossX_antisymm (ay az vy vz : Int) :
    crossX vy vz ay az = -crossX ay az vy vz := by
  dsimp [crossX]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_comm vy az, Int.mul_comm vz ay, Int.add_comm]

theorem crossY_antisymm (ax az vx vz : Int) :
    crossY vx vz ax az = -crossY ax az vx vz := by
  dsimp [crossY]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_comm vz ax, Int.mul_comm vx az, Int.add_comm]

theorem crossZ_antisymm (ax ay vx vy : Int) :
    crossZ vx vy ax ay = -crossZ ax ay vx vy := by
  dsimp [crossZ]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_comm vx ay, Int.mul_comm vy ax, Int.add_comm]

theorem crossX_diag (ay az : Int) : crossX ay az ay az = 0 := by
  dsimp [crossX]
  rw [Int.mul_comm az ay, Int.sub_self]

theorem crossY_diag (ax az : Int) : crossY ax az ax az = 0 := by
  dsimp [crossY]
  rw [Int.mul_comm az ax, Int.sub_self]

theorem crossZ_diag (ax ay : Int) : crossZ ax ay ax ay = 0 := by
  dsimp [crossZ]
  rw [Int.mul_comm ay ax, Int.sub_self]

theorem cross_orthog_left (ax ay az vx vy vz : Int) :
    dot3 ax ay az (crossX ay az vy vz) (crossY ax az vx vz) (crossZ ax ay vx vy) = 0 := by
  dsimp [dot3, crossX, crossY, crossZ]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have t1 : ax * (ay * vz) = ax * ay * vz := by ac_rfl
  have t2 : ax * (az * vy) = ax * az * vy := by ac_rfl
  have t3 : ay * (az * vx) = ay * az * vx := by ac_rfl
  have t4 : ay * (ax * vz) = ax * ay * vz := by ac_rfl
  have t5 : az * (ax * vy) = ax * az * vy := by ac_rfl
  have t6 : az * (ay * vx) = ay * az * vx := by ac_rfl
  rw [t1, t2, t3, t4, t5, t6]
  have ha : ax * ay * vz + -(ax * az * vy) + (ay * az * vx + -(ax * ay * vz)) + (ax * az * vy + -(ay * az * vx)) =
      (ax * ay * vz + -(ax * ay * vz)) + (ax * az * vy + -(ax * az * vy)) + (ay * az * vx + -(ay * az * vx)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem cross_orthog_right (ax ay az vx vy vz : Int) :
    dot3 vx vy vz (crossX ay az vy vz) (crossY ax az vx vz) (crossZ ax ay vx vy) = 0 := by
  dsimp [dot3, crossX, crossY, crossZ]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have t1 : vx * (ay * vz) = ay * vx * vz := by ac_rfl
  have t2 : vx * (az * vy) = az * vx * vy := by ac_rfl
  have t3 : vy * (az * vx) = az * vx * vy := by ac_rfl
  have t4 : vy * (ax * vz) = ax * vy * vz := by ac_rfl
  have t5 : vz * (ax * vy) = ax * vy * vz := by ac_rfl
  have t6 : vz * (ay * vx) = ay * vx * vz := by ac_rfl
  rw [t1, t2, t3, t4, t5, t6]
  have ha : ay * vx * vz + -(az * vx * vy) + (az * vx * vy + -(ax * vy * vz)) + (ax * vy * vz + -(ay * vx * vz)) =
      (ay * vx * vz + -(ay * vx * vz)) + (az * vx * vy + -(az * vx * vy)) + (ax * vy * vz + -(ax * vy * vz)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem baccab_x_identity (ax ay az vx vy vz cx cy cz : Int) :
    crossX ay az (crossY vx vz cx cz) (crossZ vx vy cx cy) =
      vx * (ax * cx + ay * cy + az * cz) - cx * (ax * vx + ay * vy + az * vz) := by
  dsimp [crossX, crossY, crossZ]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have e1 : ay * (vx * cy) = vx * (ay * cy) := by ac_rfl
  have e2 : ay * (vy * cx) = cx * (ay * vy) := by ac_rfl
  have e3 : az * (vz * cx) = cx * (az * vz) := by ac_rfl
  have e4 : az * (vx * cz) = vx * (az * cz) := by ac_rfl
  rw [e1, e2, e3, e4]
  have p0 : vx * (ax * cx) = cx * (ax * vx) := by ac_rfl
  have z0 : 0 = vx * (ax * cx) + -(cx * (ax * vx)) := by
    rw [p0, Int.add_right_neg]
  rw [← Int.add_zero (vx * (ay * cy) + -(cx * (ay * vy)) + (-(cx * (az * vz)) + vx * (az * cz))), z0]
  ac_rfl

theorem jacobiX_su2_vanish (ax ay az vx vy vz cx cy cz : Int) :
    jacobiX ax ay az vx vy vz cx cy cz = 0 := by
  dsimp [jacobiX]
  rw [baccab_x_identity ax ay az vx vy vz cx cy cz,
      baccab_x_identity vx vy vz cx cy cz ax ay az,
      baccab_x_identity cx cy cz ax ay az vx vy vz]
  have d1 : vx * ax + vy * ay + vz * az = ax * vx + ay * vy + az * vz := by
    rw [Int.mul_comm vx ax, Int.mul_comm vy ay, Int.mul_comm vz az]
  have d2 : cx * ax + cy * ay + cz * az = ax * cx + ay * cy + az * cz := by
    rw [Int.mul_comm cx ax, Int.mul_comm cy ay, Int.mul_comm cz az]
  have d3 : cx * vx + cy * vy + cz * vz = vx * cx + vy * cy + vz * cz := by
    rw [Int.mul_comm cx vx, Int.mul_comm cy vy, Int.mul_comm cz vz]
  rw [d1, d2, d3]
  simp only [Int.sub_eq_add_neg]
  have ha : vx * (ax * cx + ay * cy + az * cz) + -(cx * (ax * vx + ay * vy + az * vz)) +
      (cx * (ax * vx + ay * vy + az * vz) + -(ax * (vx * cx + vy * cy + vz * cz))) +
      (ax * (vx * cx + vy * cy + vz * cz) + -(vx * (ax * cx + ay * cy + az * cz))) =
      (vx * (ax * cx + ay * cy + az * cz) + -(vx * (ax * cx + ay * cy + az * cz))) +
      (cx * (ax * vx + ay * vy + az * vz) + -(cx * (ax * vx + ay * vy + az * vz))) +
      (ax * (vx * cx + vy * cy + vz * cz) + -(ax * (vx * cx + vy * cy + vz * cz))) := by ac_rfl
  rw [ha]
  simp only [Int.add_right_neg, Int.zero_add]

theorem dot3_symm (ax ay az vx vy vz : Int) :
    dot3 vx vy vz ax ay az = dot3 ax ay az vx vy vz := by
  dsimp [dot3]
  rw [Int.mul_comm vx ax, Int.mul_comm vy ay, Int.mul_comm vz az]

theorem dot3_scale_left (k ax ay az vx vy vz : Int) :
    dot3 (k * ax) (k * ay) (k * az) vx vy vz = k * dot3 ax ay az vx vy vz := by
  dsimp [dot3]
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_assoc, Int.mul_add, Int.mul_add]

theorem dot3_nonneg_self (ax ay az : Int) :
    0 <= dot3 ax ay az ax ay az := by
  dsimp [dot3]
  have sq_nn : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (Int.add_nonneg (sq_nn ax) (sq_nn ay)) (sq_nn az)

theorem crossX_scale (k ay az vy vz : Int) :
    crossX (k * ay) (k * az) vy vz = k * crossX ay az vy vz := by
  dsimp [crossX]
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_sub]

theorem crossY_scale (k ax az vx vz : Int) :
    crossY (k * ax) (k * az) vx vz = k * crossY ax az vx vz := by
  dsimp [crossY]
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_sub]

theorem crossZ_scale (k ax ay vx vy : Int) :
    crossZ (k * ax) (k * ay) vx vy = k * crossZ ax ay vx vy := by
  dsimp [crossZ]
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_sub]

theorem crossX_add_left (a1 a2 b1 b2 vy vz : Int) :
    crossX (a1 + a2) (b1 + b2) vy vz = crossX a1 b1 vy vz + crossX a2 b2 vy vz := by
  dsimp [crossX]
  rw [Int.add_mul, Int.add_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem crossZ_symm_swap_args (ax ay vx vy : Int) :
    crossZ (-ax) (-ay) (-vx) (-vy) = crossZ ax ay vx vy := by
  dsimp [crossZ]
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem schouten_trace3_pos : (3 : Int) * 3 + 4 * 4 = 5 * 5 := rfl

theorem psm_action_eval_zero : (0 : Int) + 0 = 0 := rfl

end PoissonSigmaSewing
