namespace DiracFoldyWouthuysenAxial

def crossX (uy uz vy vz : Int) : Int := uy * vz - uz * vy
def crossY (uz ux vz vx : Int) : Int := uz * vx - ux * vz
def crossZ (ux uy vx vy : Int) : Int := ux * vy - uy * vx
def dot3 (ax ay az bx_ by_ bz : Int) : Int := ax * bx_ + ay * by_ + az * bz
def effMass (m s : Int) : Int := m + s
def sumPot (v s : Int) : Int := v + s
def diffPot (v s : Int) : Int := v - s
def fwSpinOrbitNum (sx sy sz vx vy vz sxp syp szp : Int) : Int :=
  dot3 sx sy sz (crossX vy vz syp szp) (crossY vz vx szp sxp) (crossZ vx vy sxp syp)

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

private theorem add_sub_add_cancel_left (t u v : Int) : (t + u) - (t + v) = u - v := by
  have s1 : (t + u) - (t + v) = (t + u) + -(t + v) := Int.sub_eq_add_neg
  have s2 : u - v = u + -v := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, swap4 t u (-t) (-v), Int.add_right_neg, Int.zero_add]

private theorem two_mul_eq_add_self (a : Int) : 2 * a = a + a := by
  have h : (2 : Int) = 1 + 1 := by decide
  rw [h, Int.add_mul, Int.one_mul]

private theorem sub_add_sub_comm_neg (a b c d : Int) :
    (a + b) * (c - d) - (c + d) * (a - b) = -2 * (a * d - c * b) := by
  have p1 : (a + b) * (c - d) = (a * c + -(b * d)) + (-(a * d) + b * c) := by
    have s1 : a * c - a * d = a * c + -(a * d) := Int.sub_eq_add_neg
    have s2 : b * c - b * d = b * c + -(b * d) := Int.sub_eq_add_neg
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, s1, s2]
    have hc : b * c + -(b * d) = -(b * d) + b * c := Int.add_comm (b * c) (-(b * d))
    rw [hc, swap4 (a * c) (-(a * d)) (-(b * d)) (b * c)]
  have p2 : (c + d) * (a - b) = (a * c + -(b * d)) + (-(b * c) + a * d) := by
    have s1 : a * c - b * c = a * c + -(b * c) := Int.sub_eq_add_neg
    have s2 : a * d - b * d = a * d + -(b * d) := Int.sub_eq_add_neg
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub,
        Int.mul_comm c a, Int.mul_comm c b, Int.mul_comm d a, Int.mul_comm d b, s1, s2]
    have hc : a * d + -(b * d) = -(b * d) + a * d := Int.add_comm (a * d) (-(b * d))
    rw [hc, swap4 (a * c) (-(b * c)) (-(b * d)) (a * d)]
  have p3 : (-(a * d) + b * c) - (-(b * c) + a * d) = -2 * (a * d - c * b) := by
    have s1 : (-(a * d) + b * c) - (-(b * c) + a * d) =
        (-(a * d) + b * c) + -(-(b * c) + a * d) := Int.sub_eq_add_neg
    have s2 : a * d - b * c = a * d + -(b * c) := Int.sub_eq_add_neg
    rw [s1, Int.neg_add, Int.neg_neg]
    have hc : b * c + -(a * d) = -(a * d) + b * c := Int.add_comm (b * c) (-(a * d))
    rw [hc, swap4 (-(a * d)) (b * c) (-(a * d)) (b * c)]
    rw [Int.mul_comm c b, s2, Int.mul_add, Int.mul_neg]
    have hn : (-2 : Int) = -(2 : Int) := by decide
    rw [hn, Int.neg_mul, Int.neg_mul, Int.neg_neg, two_mul_eq_add_self (a * d), two_mul_eq_add_self (b * c)]
    rw [Int.neg_add, Int.add_comm (-(a * d) + -(a * d)) (b * c + b * c)]
  rw [p1, p2, add_sub_add_cancel_left (a * c + -(b * d)) (-(a * d) + b * c) (-(b * c) + a * d), p3]

theorem thm01_cross_antisymm_x (uy uz vy vz : Int) :
    crossX uy uz vy vz = -crossX vy vz uy uz := by
  dsimp [crossX]
  have s1 : uy * vz - uz * vy = uy * vz + -(uz * vy) := Int.sub_eq_add_neg
  have s2 : vy * uz - vz * uy = vy * uz + -(vz * uy) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_neg, Int.mul_comm vy uz, Int.mul_comm vz uy]
  exact Int.add_comm (uy * vz) (-(uz * vy))

theorem thm02_cross_antisymm_y (uz ux vz vx : Int) :
    crossY uz ux vz vx = -crossY vz vx uz ux := by
  dsimp [crossY]
  have s1 : uz * vx - ux * vz = uz * vx + -(ux * vz) := Int.sub_eq_add_neg
  have s2 : vz * ux - vx * uz = vz * ux + -(vx * uz) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_neg, Int.mul_comm vz ux, Int.mul_comm vx uz]
  exact Int.add_comm (uz * vx) (-(ux * vz))

theorem thm03_cross_antisymm_z (ux uy vx vy : Int) :
    crossZ ux uy vx vy = -crossZ vx vy ux uy := by
  dsimp [crossZ]
  have s1 : ux * vy - uy * vx = ux * vy + -(uy * vx) := Int.sub_eq_add_neg
  have s2 : vx * uy - vy * ux = vx * uy + -(vy * ux) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_neg, Int.mul_comm vx uy, Int.mul_comm vy ux]
  exact Int.add_comm (ux * vy) (-(uy * vx))

theorem thm04_cross_self_zero_x (uy uz : Int) : crossX uy uz uy uz = 0 := by
  dsimp [crossX]; rw [Int.mul_comm uz uy]; exact Int.sub_self (uy * uz)

theorem thm05_cross_self_zero_y (uz ux : Int) : crossY uz ux uz ux = 0 := by
  dsimp [crossY]; rw [Int.mul_comm ux uz]; exact Int.sub_self (uz * ux)

theorem thm06_cross_self_zero_z (ux uy : Int) : crossZ ux uy ux uy = 0 := by
  dsimp [crossZ]; rw [Int.mul_comm uy ux]; exact Int.sub_self (ux * uy)

theorem thm07_cross_sum_diff_x (vy vz sy sz : Int) :
    crossX (sumPot vy sy) (sumPot vz sz) (diffPot vy sy) (diffPot vz sz) =
      -2 * crossX vy vz sy sz := by
  dsimp [crossX, sumPot, diffPot]
  exact sub_add_sub_comm_neg vy sy vz sz

theorem thm08_cross_sum_diff_y (vz vx sz sx : Int) :
    crossY (sumPot vz sz) (sumPot vx sx) (diffPot vz sz) (diffPot vx sx) =
      -2 * crossY vz vx sz sx := by
  dsimp [crossY, sumPot, diffPot]
  exact sub_add_sub_comm_neg vz sz vx sx

theorem thm09_cross_sum_diff_z (vx vy sx sy : Int) :
    crossZ (sumPot vx sx) (sumPot vy sy) (diffPot vx sx) (diffPot vy sy) =
      -2 * crossZ vx vy sx sy := by
  dsimp [crossZ, sumPot, diffPot]
  exact sub_add_sub_comm_neg vx sx vy sy

theorem thm10_fw_spin_orbit_sum_diff_equivalence (sx sy sz vx vy vz spx spy spz : Int) :
    fwSpinOrbitNum sx sy sz (sumPot vx spx) (sumPot vy spy) (sumPot vz spz)
      (diffPot vx spx) (diffPot vy spy) (diffPot vz spz) =
      -2 * fwSpinOrbitNum sx sy sz vx vy vz spx spy spz := by
  dsimp [fwSpinOrbitNum, dot3]
  rw [thm07_cross_sum_diff_x vy vz spy spz,
      thm08_cross_sum_diff_y vz vx spz spx,
      thm09_cross_sum_diff_z vx vy spx spy]
  rw [← Int.mul_assoc sx (-2), Int.mul_comm sx (-2), Int.mul_assoc (-2) sx,
      ← Int.mul_assoc sy (-2), Int.mul_comm sy (-2), Int.mul_assoc (-2) sy,
      ← Int.mul_assoc sz (-2), Int.mul_comm sz (-2), Int.mul_assoc (-2) sz,
      ← Int.mul_add, ← Int.mul_add]

theorem thm11_dot_cross_orthogonal_left (ux uy uz vx vy vz : Int) :
    dot3 ux uy uz (crossX uy uz vy vz) (crossY uz ux vz vx) (crossZ ux uy vx vy) = 0 := by
  dsimp [dot3, crossX, crossY, crossZ]
  have s1 : ux * (uy * vz) - ux * (uz * vy) = ux * (uy * vz) + -(ux * (uz * vy)) := Int.sub_eq_add_neg
  have s2 : uy * (uz * vx) - uy * (ux * vz) = uy * (uz * vx) + -(uy * (ux * vz)) := Int.sub_eq_add_neg
  have s3 : uz * (ux * vy) - uz * (uy * vx) = uz * (ux * vy) + -(uz * (uy * vx)) := Int.sub_eq_add_neg
  rw [Int.mul_sub, Int.mul_sub, Int.mul_sub, s1, s2, s3]
  have h1 : ux * (uy * vz) = uy * (ux * vz) := by
    rw [← Int.mul_assoc ux uy vz, Int.mul_comm ux uy, Int.mul_assoc uy ux vz]
  have h2 : uy * (uz * vx) = uz * (uy * vx) := by
    rw [← Int.mul_assoc uy uz vx, Int.mul_comm uy uz, Int.mul_assoc uz uy vx]
  have h3 : ux * (uz * vy) = uz * (ux * vy) := by
    rw [← Int.mul_assoc ux uz vy, Int.mul_comm ux uz, Int.mul_assoc uz ux vy]
  rw [h1, h2, h3]
  have g1 : (uy * (ux * vz) + -(uz * (ux * vy))) + (uz * (uy * vx) + -(uy * (ux * vz))) =
      uz * (uy * vx) + -(uz * (ux * vy)) := by
    rw [Int.add_comm (uz * (uy * vx)) (-(uy * (ux * vz))),
        swap4 (uy * (ux * vz)) (-(uz * (ux * vy))) (-(uy * (ux * vz))) (uz * (uy * vx)),
        Int.add_right_neg, Int.zero_add, Int.add_comm (-(uz * (ux * vy))) (uz * (uy * vx))]
  rw [g1, Int.add_comm (uz * (uy * vx)) (-(uz * (ux * vy))),
      swap4 (-(uz * (ux * vy))) (uz * (uy * vx)) (uz * (ux * vy)) (-(uz * (uy * vx))),
      Int.add_left_neg, Int.add_right_neg, Int.zero_add]

theorem thm12_dot_cross_orthogonal_right (ux uy uz vx vy vz : Int) :
    dot3 vx vy vz (crossX uy uz vy vz) (crossY uz ux vz vx) (crossZ ux uy vx vy) = 0 := by
  have h0 : dot3 vx vy vz (crossX vy vz uy uz) (crossY vz vx uz ux) (crossZ vx vy ux uy) = 0 :=
    thm11_dot_cross_orthogonal_left vx vy vz ux uy uz
  dsimp [dot3] at h0 ⊢
  rw [thm01_cross_antisymm_x uy uz vy vz,
      thm02_cross_antisymm_y uz ux vz vx,
      thm03_cross_antisymm_z ux uy vx vy,
      Int.mul_neg, Int.mul_neg, Int.mul_neg,
      ← Int.neg_add, ← Int.neg_add, h0]
  decide

theorem thm13_pot_reconstruction_v (v s : Int) :
    sumPot v s + diffPot v s = 2 * v := by
  dsimp [sumPot, diffPot]
  have s1 : v - s = v + -s := Int.sub_eq_add_neg
  rw [s1, swap4 v s v (-s), Int.add_right_neg, Int.add_zero, two_mul_eq_add_self v]

theorem thm14_pot_reconstruction_s (v s : Int) :
    sumPot v s - diffPot v s = 2 * s := by
  dsimp [sumPot, diffPot]
  have s1 : (v + s) - (v - s) = (v + s) + -(v - s) := Int.sub_eq_add_neg
  have s2 : v - s = v + -s := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_neg,
      swap4 v s (-v) s, Int.add_right_neg, Int.zero_add, two_mul_eq_add_self s]

theorem thm15_eff_mass_pos (hm : -s < m) : 0 < effMass m s := by
  dsimp [effMass]
  have ha := Int.add_lt_add_right hm s
  rw [Int.add_left_neg] at ha
  exact ha

theorem thm16_eff_mass_cube_pos (hpos : 0 < effMass m s) :
    0 < effMass m s * effMass m s * effMass m s := by
  exact Int.mul_pos (Int.mul_pos hpos hpos) hpos

theorem thm17_eff_mass_monotone_s (hs : s1 ≤ s2) :
    effMass m s1 ≤ effMass m s2 := by
  dsimp [effMass]
  exact Int.add_le_add_left hs m

theorem thm18_axial_cross_z_zero (cx cy dVr dSr : Int) :
    crossZ (cx * dVr) (cy * dVr) (cx * dSr) (cy * dSr) = 0 := by
  dsimp [crossZ]
  have h1 : (cx * dVr) * (cy * dSr) = (cy * dVr) * (cx * dSr) := by
    rw [Int.mul_assoc cx dVr (cy * dSr), Int.mul_comm dVr (cy * dSr),
        Int.mul_assoc cy dSr dVr, Int.mul_comm dSr dVr,
        ← Int.mul_assoc cx cy (dVr * dSr), Int.mul_comm cx cy,
        Int.mul_assoc cy cx (dVr * dSr),
        Int.mul_comm cx (dVr * dSr), Int.mul_assoc dVr dSr cx,
        ← Int.mul_assoc cy dVr (dSr * cx), Int.mul_comm dSr cx]
  exact Int.sub_eq_zero.mpr h1

theorem thm19_hermitian_coeff_split (x : Int) :
    (-1 : Int) * x - x = -2 * x := by
  have hn : (-1 : Int) * x = -x := by rw [Int.neg_mul, Int.one_mul]
  have s1 : -x - x = -x + -x := Int.sub_eq_add_neg
  have h2 : (-2 : Int) = -(2 : Int) := by decide
  rw [hn, s1, h2, Int.neg_mul, two_mul_eq_add_self x, Int.neg_add]

theorem thm20_fw_spin_orbit_zero_parallel (sx sy sz vx vy vz : Int) :
    fwSpinOrbitNum sx sy sz vx vy vz vx vy vz = 0 := by
  dsimp [fwSpinOrbitNum, dot3]
  rw [thm04_cross_self_zero_x vy vz,
      thm05_cross_self_zero_y vz vx,
      thm06_cross_self_zero_z vx vy,
      Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero]

end DiracFoldyWouthuysenAxial
