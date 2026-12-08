/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11686
  Zhang et al. — WorldBind 4D Rigid Pinhole Correspondence & CFG Weights
  (20 theorems, Init-only).
-/

namespace WorldbindRigidBackprojViewAngle

def cfgWeightNum (cr cs : Int) : Int := 1 + (cr - 1) + (cs - cr)

def rigidTrans (r p t : Int) : Int := r * p + t

def rigidBack (r x t : Int) : Int := r * (x - t)

theorem cfgWeightNum_conservation (cr cs : Int) :
    cfgWeightNum cr cs = cs := by
  unfold cfgWeightNum
  rw [@Int.sub_eq_add_neg cr 1, @Int.sub_eq_add_neg cs cr]
  rw [Int.add_comm cr (-1), <- Int.add_assoc 1 (-1) cr, Int.add_right_neg, Int.zero_add]
  rw [Int.add_comm cs (-cr), <- Int.add_assoc cr (-cr) cs]
  rw [Int.add_right_neg, Int.zero_add]

theorem cfgWeightNum_at_one (cs : Int) : cfgWeightNum 1 cs = cs :=
  cfgWeightNum_conservation 1 cs

theorem cfgWeightNum_equal (c : Int) : cfgWeightNum c c = c :=
  cfgWeightNum_conservation c c

theorem rigidTrans_zero_t (r p : Int) : rigidTrans r p 0 = r * p :=
  Int.add_zero (r * p)

theorem rigidTrans_zero_p (r t : Int) : rigidTrans r 0 t = t := by
  unfold rigidTrans
  rw [Int.mul_zero, Int.zero_add]

theorem rigidBack_at_t (r t : Int) : rigidBack r t t = 0 := by
  unfold rigidBack
  rw [Int.sub_self t, Int.mul_zero]

theorem rigidBack_inv_pos1 (p t : Int) : rigidBack 1 (rigidTrans 1 p t) t = p := by
  unfold rigidBack rigidTrans
  rw [Int.one_mul, Int.one_mul, Int.add_sub_cancel]

theorem rigidBack_inv_neg1 (p t : Int) : rigidBack (-1) (rigidTrans (-1) p t) t = p := by
  unfold rigidBack rigidTrans
  rw [Int.add_sub_cancel, <- Int.mul_assoc (-1) (-1) p]
  have hm : (-1 : Int) * (-1) = 1 := rfl
  rw [hm, Int.one_mul]

theorem wb_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem proj_xy_norm_preserved (c s x y : Int) (hcs : c * c + s * s = 1) :
    (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y)
      = x * x + y * y := by
  rw [@Int.sub_eq_add_neg (c * x) (s * y)]
  rw [Int.add_mul (c * x) (-(s * y)) (c * x + -(s * y))]
  rw [@Int.mul_add (c * x) (c * x) (-(s * y)), @Int.mul_add (-(s * y)) (c * x) (-(s * y))]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul (s * y) (s * y), Int.neg_neg]
  rw [Int.add_mul (s * x) (c * y) (s * x + c * y)]
  rw [@Int.mul_add (s * x) (s * x) (c * y), @Int.mul_add (c * y) (s * x) (c * y)]
  have h1 : (c * x) * (s * y) = (c * s) * (x * y) := by
    rw [Int.mul_assoc c x (s * y), Int.mul_comm x (s * y), Int.mul_assoc s y x, Int.mul_comm y x, <- Int.mul_assoc c s (x * y)]
  have h2 : (s * y) * (c * x) = (c * s) * (x * y) := by rw [Int.mul_comm (s * y) (c * x), h1]
  have h3 : (s * x) * (c * y) = (c * s) * (x * y) := by
    rw [Int.mul_assoc s x (c * y), Int.mul_comm x (c * y), Int.mul_assoc c y x, Int.mul_comm y x, <- Int.mul_assoc s c (x * y), Int.mul_comm s c]
  have h4 : (c * y) * (s * x) = (c * s) * (x * y) := by rw [Int.mul_comm (c * y) (s * x), h3]
  have hcc : (c * x) * (c * x) = (c * c) * (x * x) :=
    (by rw [Int.mul_assoc c c (x * x), <- Int.mul_assoc c x x, Int.mul_comm (c * x) x, <- Int.mul_assoc c x (c * x)] :
      (c * c) * (x * x) = (c * x) * (c * x)).symm
  have hss : (s * y) * (s * y) = (s * s) * (y * y) :=
    (by rw [Int.mul_assoc s s (y * y), <- Int.mul_assoc s y y, Int.mul_comm (s * y) y, <- Int.mul_assoc s y (s * y)] :
      (s * s) * (y * y) = (s * y) * (s * y)).symm
  have hsx : (s * x) * (s * x) = (s * s) * (x * x) :=
    (by rw [Int.mul_assoc s s (x * x), <- Int.mul_assoc s x x, Int.mul_comm (s * x) x, <- Int.mul_assoc s x (s * x)] :
      (s * s) * (x * x) = (s * x) * (s * x)).symm
  have hcy : (c * y) * (c * y) = (c * c) * (y * y) :=
    (by rw [Int.mul_assoc c c (y * y), <- Int.mul_assoc c y y, Int.mul_comm (c * y) y, <- Int.mul_assoc c y (c * y)] :
      (c * c) * (y * y) = (c * y) * (c * y)).symm
  rw [h1, h2, h3, h4, hcc, hss, hsx, hcy]
  let k : Int := c * s * (x * y)
  change ((c * c) * (x * x) + -k + (-k + (s * s) * (y * y))) +
      ((s * s) * (x * x) + k + (k + (c * c) * (y * y))) = x * x + y * y
  have hL : (c * c) * (x * x) + -k + (-k + (s * s) * (y * y))
      = ((c * c) * (x * x) + (s * s) * (y * y)) + (-k + -k) := by
    rw [Int.add_assoc ((c * c) * (x * x)) (-k) (-k + (s * s) * (y * y)), <- Int.add_assoc (-k) (-k) ((s * s) * (y * y)), Int.add_comm (-k + -k) ((s * s) * (y * y)), <- Int.add_assoc ((c * c) * (x * x)) ((s * s) * (y * y)) (-k + -k)]
  have hR : (s * s) * (x * x) + k + (k + (c * c) * (y * y))
      = ((s * s) * (x * x) + (c * c) * (y * y)) + (k + k) := by
    rw [Int.add_assoc ((s * s) * (x * x)) k (k + (c * c) * (y * y)), <- Int.add_assoc k k ((c * c) * (y * y)), Int.add_comm (k + k) ((c * c) * (y * y)), <- Int.add_assoc ((s * s) * (x * x)) ((c * c) * (y * y)) (k + k)]
  rw [hL, hR, Int.add_assoc ((c * c) * (x * x) + (s * s) * (y * y)) (-k + -k)]
  rw [Int.add_comm ((s * s) * (x * x) + (c * c) * (y * y)) (k + k), <- Int.add_assoc (-k + -k) (k + k) _, <- @Int.neg_add k k, Int.add_left_neg, Int.zero_add]
  -- Pair (c*c)*(x*x) + (s*s)*(x*x) and (c*c)*(y*y) + (s*s)*(y*y):
  rw [Int.add_assoc ((c * c) * (x * x)) ((s * s) * (y * y)), Int.add_comm ((s * s) * (x * x)) ((c * c) * (y * y))]
  rw [<- Int.add_assoc ((s * s) * (y * y)) ((c * c) * (y * y)) ((s * s) * (x * x)), Int.add_comm (((s * s) * (y * y)) + (c * c) * (y * y)) ((s * s) * (x * x))]
  rw [<- Int.add_assoc ((c * c) * (x * x)) ((s * s) * (x * x)) _, <- Int.add_mul (c * c) (s * s) (x * x)]
  rw [Int.add_comm (s * s * (y * y)) (c * c * (y * y)), <- Int.add_mul (c * c) (s * s) (y * y), hcs, Int.one_mul, Int.one_mul]

theorem view_cone_bound_nonneg (dot cosMaxN : Int) (h : cosMaxN <= dot)
    (hc : 0 <= cosMaxN) : 0 <= dot * dot - cosMaxN * cosMaxN := by
  have h1 : cosMaxN * cosMaxN <= dot * dot :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_left h hc) (Int.mul_le_mul_of_nonneg_right h (Int.le_trans hc h))
  exact Int.sub_nonneg_of_le h1

theorem view_cone_diag (x : Int) : x * x - x * x = 0 := Int.sub_self (x * x)

theorem view_cone_zero_cos (dot : Int) : 0 <= dot * dot - 0 * 0 := by
  rw [Int.mul_zero, Int.sub_zero]
  exact wb_sq_nonneg dot

theorem rigidTrans_mono_p {r p1 p2 t : Int} (hr : 0 <= r) (h : p1 <= p2) :
    rigidTrans r p1 t <= rigidTrans r p2 t :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h hr) t

theorem rigidBack_mono_x {r x1 x2 t : Int} (hr : 0 <= r) (h : x1 <= x2) :
    rigidBack r x1 t <= rigidBack r x2 t :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right h t) hr

theorem rigidTrans_shift_t (r p t dt : Int) :
    rigidTrans r p (t + dt) = rigidTrans r p t + dt :=
  (Int.add_assoc (r * p) t dt).symm

theorem cfgWeight_mid_gap (cr : Int) : 1 + (cr - 1) = cr := by
  rw [Int.add_comm 1 (cr - 1), Int.sub_add_cancel]

theorem cfgWeightNum_sample : cfgWeightNum 3 7 = 7 := rfl

theorem rigidTrans_sample : rigidTrans 2 5 3 = 13 := rfl

theorem rigidBack_sample : rigidBack 2 13 3 = 20 := rfl

end WorldbindRigidBackprojViewAngle
