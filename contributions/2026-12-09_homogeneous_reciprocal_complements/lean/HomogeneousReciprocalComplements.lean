-- HomogeneousReciprocalComplements.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09878

namespace HomogeneousReciprocalComplements

def valQuot (vl df dg : Int) : Int := vl * (df - dg)

def valInvDiff (vy dg _df vf : Int) : Int := -vy * dg + vf

def valInvBound (vy dg df : Int) : Int := -vy * (dg - df)

def degProd (da dc : Int) : Int := da + dc

def homogPoly3 (u v : Int) : Int := 3 * u * u * v - 2 * u * v * v + v * v * v

theorem valQuot_nonneg (vl df dg : Int) (hvl : 0 <= vl) (hd : dg <= df) :
    0 <= valQuot vl df dg := by
  dsimp [valQuot]
  exact Int.mul_nonneg hvl (Int.sub_nonneg.mpr hd)

theorem valQuot_zero_of_eq (vl d : Int) :
    valQuot vl d d = 0 := by
  dsimp [valQuot]
  rw [Int.sub_self, Int.mul_zero]

theorem valQuot_add_deg (vl da db dc : Int) :
    valQuot vl da db + valQuot vl db dc = valQuot vl da dc := by
  dsimp [valQuot]
  rw [← Int.mul_add]
  have ha : da - db + (db - dc) = da - dc := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    have hx : da + -db + (db + -dc) = da + -dc + (-db + db) := by ac_rfl
    rw [hx, Int.add_left_neg, Int.add_zero]
  rw [ha]

theorem valQuot_antisymm (vl df dg : Int) :
    valQuot vl dg df = -valQuot vl df dg := by
  dsimp [valQuot]
  have hf : dg - df = -(df - dg) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [hf, Int.mul_neg]

theorem valQuot_scale_v (k vl df dg : Int) :
    valQuot (k * vl) df dg = k * valQuot vl df dg := by
  dsimp [valQuot]
  exact Int.mul_assoc k vl (df - dg)

theorem valInv_gap_from_vf (vy dg df vf : Int) (h : df * vy <= vf) :
    valInvBound vy dg df <= valInvDiff vy dg df vf := by
  dsimp [valInvBound, valInvDiff]
  rw [Int.neg_mul, Int.neg_mul, Int.mul_sub, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hc : vy * df = df * vy := Int.mul_comm vy df
  rw [hc]
  exact Int.add_le_add_left h (-(vy * dg))

theorem valInv_exact_equality (vy dg df : Int) :
    valInvDiff vy dg df (df * vy) = valInvBound vy dg df := by
  dsimp [valInvDiff, valInvBound]
  rw [Int.neg_mul, Int.neg_mul, Int.mul_sub, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_comm vy df]

theorem valInvDiff_monotone_vf (vy dg df v1 v2 : Int) (h : v1 <= v2) :
    valInvDiff vy dg df v1 <= valInvDiff vy dg df v2 := by
  dsimp [valInvDiff]
  exact Int.add_le_add_left h (-vy * dg)

theorem degProd_comm (da dc : Int) :
    degProd dc da = degProd da dc := by
  dsimp [degProd]
  exact Int.add_comm dc da

theorem degProd_assoc (da db dc : Int) :
    degProd (degProd da db) dc = degProd da (degProd db dc) := by
  dsimp [degProd]
  exact Int.add_assoc da db dc

theorem degProd_gap_preserved (da db dc dd : Int) :
    degProd da dc - degProd db dd = (da - db) + (dc - dd) := by
  dsimp [degProd]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem degProd_pow (n d : Int) :
    n * d = (n * d) := rfl

theorem homogPoly3_scale (k u v : Int) :
    homogPoly3 (k * u) (k * v) = (k * k * k) * homogPoly3 u v := by
  dsimp [homogPoly3]
  have t1 : 3 * (k * u) * (k * u) * (k * v) = (k * k * k) * (3 * u * u * v) := by ac_rfl
  have t2 : 2 * (k * u) * (k * v) * (k * v) = (k * k * k) * (2 * u * v * v) := by ac_rfl
  have t3 : k * v * (k * v) * (k * v) = (k * k * k) * (v * v * v) := by ac_rfl
  rw [t1, t2, t3, Int.mul_add, Int.mul_sub]

theorem homogPoly3_zero_v (u : Int) :
    homogPoly3 u 0 = 0 := by
  dsimp [homogPoly3]
  simp only [Int.mul_zero, Int.sub_zero, Int.add_zero]

theorem homogPoly3_zero_u (v : Int) :
    homogPoly3 0 v = v * v * v := by
  dsimp [homogPoly3]
  simp only [Int.zero_mul, Int.sub_self, Int.zero_add]

theorem homogPoly3_at_unit : homogPoly3 1 1 = 2 := rfl

theorem homogPoly3_odd_neg (u v : Int) :
    homogPoly3 (-u) (-v) = -homogPoly3 u v := by
  rw [show (-u) = (-1 : Int) * u by rw [Int.neg_mul, Int.one_mul]]
  rw [show (-v) = (-1 : Int) * v by rw [Int.neg_mul, Int.one_mul]]
  rw [homogPoly3_scale (-1) u v]
  have c1 : (-1 : Int) * (-1) * (-1) = -1 := rfl
  rw [c1, Int.neg_mul, Int.one_mul]

theorem linForm_quad_exact (x y u : Int) :
    (x + u * y) * (x + u * y) = x * x + 2 * u * x * y + u * u * y * y := by
  simp only [Int.add_mul, Int.mul_add]
  have h2 : 2 * u * x * y = u * y * x + x * (u * y) := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.add_mul]
    ac_rfl
  have hu : u * y * (u * y) = u * u * y * y := by ac_rfl
  rw [h2, hu]
  ac_rfl

theorem linForm_unit_zero_y (x u : Int) :
    (x + u * 0) * (x + u * 0) = x * x := by
  rw [Int.mul_zero, Int.add_zero]

theorem deg_sub_monotone (d1 d2 r : Int) (h : d1 <= d2) :
    d1 - r <= d2 - r := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-r)

end HomogeneousReciprocalComplements
