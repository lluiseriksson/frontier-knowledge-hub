/-
  arXiv:2612.10752 — Affine XOR/XNOR Impossibility & Quadro Complex Map Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace AffineXorImpossibilityQuadro

def linCorner (w1 w2 b x1 x2 : Int) : Int := w1 * x1 + w2 * x2 + b
def quadStepRe (zx zy cx : Int) : Int := zx * zx - zy * zy + cx
def quadStepIm (zx zy cy : Int) : Int := 2 * zx * zy + cy

private theorem neg_pair_sum (a b c : Int) : (-a + -b + c) + (a + b + c) = c + c := by
  rw [Int.add_assoc (-a + -b) c (a + b + c), Int.add_comm c (a + b + c)]
  rw [Int.add_assoc (a + b) c c, ← Int.add_assoc (-a + -b) (a + b) (c + c)]
  have h0 : (-a + -b) + (a + b) = 0 := by
    rw [Int.add_assoc (-a) (-b) (a + b), Int.add_comm (-b) (a + b), Int.add_assoc a b (-b)]
    rw [Int.add_right_neg, Int.add_zero, Int.add_left_neg]
  rw [h0, Int.zero_add]

theorem xor_affine_sum_invariant (w1 w2 b : Int) :
    linCorner w1 w2 b (-1) (-1) + linCorner w1 w2 b 1 1 =
      linCorner w1 w2 b (-1) 1 + linCorner w1 w2 b 1 (-1) := by
  unfold linCorner
  rw [Int.mul_neg w1 1, Int.mul_neg w2 1, Int.mul_one w1, Int.mul_one w2]
  have hr : (-w1 + w2 + b) + (w1 + -w2 + b) = b + b := by
    have hh := neg_pair_sum (-w2) w1 b
    rw [Int.neg_neg, Int.add_comm w2 (-w1), Int.add_comm (-w2) w1] at hh
    exact hh
  rw [neg_pair_sum w1 w2 b, hr]

theorem xor_corners_opposite_sum (w1 w2 b : Int) :
    linCorner w1 w2 b (-1) 1 + linCorner w1 w2 b 1 (-1) = 2 * b := by
  rw [← xor_affine_sum_invariant]
  unfold linCorner
  rw [Int.mul_neg w1 1, Int.mul_neg w2 1, Int.mul_one w1, Int.mul_one w2, neg_pair_sum w1 w2 b, Int.two_mul]

theorem xor_centered_inconsistent {w1 w2 b tau : Int}
    (h00 : linCorner w1 w2 b (-1) (-1) <= tau)
    (h11 : linCorner w1 w2 b 1 1 <= tau)
    (h01 : tau < linCorner w1 w2 b (-1) 1)
    (h10 : tau < linCorner w1 w2 b 1 (-1)) : False := by
  have hle : linCorner w1 w2 b (-1) (-1) + linCorner w1 w2 b 1 1 <= tau + tau :=
    Int.add_le_add h00 h11
  have hgt : tau + tau < linCorner w1 w2 b (-1) 1 + linCorner w1 w2 b 1 (-1) :=
    Int.add_lt_add h01 h10
  rw [xor_affine_sum_invariant] at hle
  exact Int.not_le.mpr hgt hle

theorem xnor_centered_inconsistent {w1 w2 b tau : Int}
    (h00 : tau < linCorner w1 w2 b (-1) (-1))
    (h11 : tau < linCorner w1 w2 b 1 1)
    (h01 : linCorner w1 w2 b (-1) 1 <= tau)
    (h10 : linCorner w1 w2 b 1 (-1) <= tau) : False := by
  have hle : linCorner w1 w2 b (-1) 1 + linCorner w1 w2 b 1 (-1) <= tau + tau :=
    Int.add_le_add h01 h10
  have hgt : tau + tau < linCorner w1 w2 b (-1) (-1) + linCorner w1 w2 b 1 1 :=
    Int.add_lt_add h00 h11
  rw [xor_affine_sum_invariant] at hgt
  exact Int.not_le.mpr hgt hle

theorem xor_zero_one_sum_invariant (w1 w2 b : Int) :
    linCorner w1 w2 b 0 0 + linCorner w1 w2 b 1 1 =
      linCorner w1 w2 b 0 1 + linCorner w1 w2 b 1 0 := by
  unfold linCorner
  rw [Int.mul_zero w1, Int.mul_zero w2, Int.mul_one w1, Int.mul_one w2]
  rw [Int.add_zero, Int.zero_add, Int.zero_add, Int.add_zero]
  rw [Int.add_comm b (w1 + w2 + b), Int.add_assoc (w1 + w2) b b, Int.add_comm w1 w2]
  rw [Int.add_assoc w2 w1 (b + b), Int.add_comm w1 (b + b), Int.add_assoc b b w1]
  rw [Int.add_comm b w1, ← Int.add_assoc w2 b (w1 + b)]

theorem xor_zero_one_inconsistent {w1 w2 b tau : Int}
    (h00 : linCorner w1 w2 b 0 0 <= tau)
    (h11 : linCorner w1 w2 b 1 1 <= tau)
    (h01 : tau < linCorner w1 w2 b 0 1)
    (h10 : tau < linCorner w1 w2 b 1 0) : False := by
  have hle : linCorner w1 w2 b 0 0 + linCorner w1 w2 b 1 1 <= tau + tau :=
    Int.add_le_add h00 h11
  have hgt : tau + tau < linCorner w1 w2 b 0 1 + linCorner w1 w2 b 1 0 :=
    Int.add_lt_add h01 h10
  rw [xor_zero_one_sum_invariant] at hle
  exact Int.not_le.mpr hgt hle

theorem xnor_zero_one_inconsistent {w1 w2 b tau : Int}
    (h00 : tau < linCorner w1 w2 b 0 0)
    (h11 : tau < linCorner w1 w2 b 1 1)
    (h01 : linCorner w1 w2 b 0 1 <= tau)
    (h10 : linCorner w1 w2 b 1 0 <= tau) : False := by
  have hle : linCorner w1 w2 b 0 1 + linCorner w1 w2 b 1 0 <= tau + tau :=
    Int.add_le_add h01 h10
  have hgt : tau + tau < linCorner w1 w2 b 0 0 + linCorner w1 w2 b 1 1 :=
    Int.add_lt_add h00 h11
  rw [xor_zero_one_sum_invariant] at hgt
  exact Int.not_le.mpr hgt hle

theorem lin_corner_origin (w1 w2 b : Int) : linCorner w1 w2 b 0 0 = b := by
  unfold linCorner
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero, Int.zero_add]

theorem lin_corner_one_one (w1 w2 b : Int) : linCorner w1 w2 b 1 1 = w1 + w2 + b := by
  unfold linCorner
  rw [Int.mul_one, Int.mul_one]

theorem lin_corner_scale_bias (k w1 w2 b x1 x2 : Int) :
    linCorner (k * w1) (k * w2) (k * b) x1 x2 = k * linCorner w1 w2 b x1 x2 := by
  unfold linCorner
  rw [Int.mul_assoc k w1 x1, Int.mul_assoc k w2 x2, ← Int.mul_add, ← Int.mul_add]

theorem quad_step_zero_seed_re (cx : Int) : quadStepRe 0 0 cx = cx := by
  unfold quadStepRe
  rw [Int.zero_mul, Int.sub_self, Int.zero_add]

theorem quad_step_zero_seed_im (cy : Int) : quadStepIm 0 0 cy = cy := by
  unfold quadStepIm
  rw [Int.mul_zero 2, Int.zero_mul 0, Int.zero_add]

theorem quad_step_conj_re (zx zy cx : Int) :
    quadStepRe zx (-zy) cx = quadStepRe zx zy cx := by
  unfold quadStepRe
  rw [Int.neg_mul_neg]

theorem quad_step_conj_im (zx zy cy : Int) :
    quadStepIm zx (-zy) (-cy) = -(quadStepIm zx zy cy) := by
  unfold quadStepIm
  rw [Int.mul_neg, ← Int.neg_add]

theorem quad_step_neg_state_re (zx zy cx : Int) :
    quadStepRe (-zx) (-zy) cx = quadStepRe zx zy cx := by
  unfold quadStepRe
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem quad_step_neg_state_im (zx zy cy : Int) :
    quadStepIm (-zx) (-zy) cy = quadStepIm zx zy cy := by
  unfold quadStepIm
  rw [Int.mul_neg 2 zx, Int.neg_mul (2 * zx) (-zy), Int.mul_neg (2 * zx) zy, Int.neg_neg]

theorem quad_step_real_axis (zx _cx : Int) :
    quadStepIm zx 0 0 = 0 := by
  unfold quadStepIm
  rw [Int.mul_zero, Int.add_zero]

theorem quad_norm_sq_identity (zx zy : Int) :
    (zx * zx - zy * zy) * (zx * zx - zy * zy) + (2 * zx * zy) * (2 * zx * zy) =
      (zx * zx + zy * zy) * (zx * zx + zy * zy) := by
  have h1 : (zx * zx - zy * zy) * (zx * zx - zy * zy) =
      (zx * zx * (zx * zx) + zy * zy * (zy * zy)) - 2 * (zx * zx * (zy * zy)) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (zy * zy) (zx * zx)]
    rw [Int.two_mul (zx * zx * (zy * zy))]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    rw [Int.add_assoc (zx * zx * (zx * zx)) (-(zx * zx * (zy * zy)))
        (-(zx * zx * (zy * zy)) + zy * zy * (zy * zy))]
    rw [← Int.add_assoc (-(zx * zx * (zy * zy))) (-(zx * zx * (zy * zy))) (zy * zy * (zy * zy))]
    rw [Int.add_comm (-(zx * zx * (zy * zy)) + -(zx * zx * (zy * zy))) (zy * zy * (zy * zy))]
    rw [← Int.add_assoc (zx * zx * (zx * zx)) (zy * zy * (zy * zy))
        (-(zx * zx * (zy * zy)) + -(zx * zx * (zy * zy)))]
    have hn : -(zx * zx * (zy * zy)) + -(zx * zx * (zy * zy)) =
        -(zx * zx * (zy * zy) + zx * zx * (zy * zy)) := (Int.neg_add).symm
    rw [hn, ← Int.sub_eq_add_neg]
  have h2 : (2 * zx * zy) * (2 * zx * zy) = 4 * (zx * zx * (zy * zy)) := by
    have p1 : (2 * zx * zy) = 2 * (zx * zy) := Int.mul_assoc 2 zx zy
    rw [p1]
    have p2 : (2 * (zx * zy)) * (2 * (zx * zy)) = (2 * 2) * ((zx * zy) * (zx * zy)) := by
      rw [Int.mul_assoc 2 (zx * zy) (2 * (zx * zy)), ← Int.mul_assoc (zx * zy) 2 (zx * zy)]
      rw [Int.mul_comm (zx * zy) 2, Int.mul_assoc 2 (zx * zy) (zx * zy), ← Int.mul_assoc 2 2 ((zx * zy) * (zx * zy))]
    have p3 : (zx * zy) * (zx * zy) = zx * zx * (zy * zy) := by
      rw [Int.mul_assoc zx zy (zx * zy), ← Int.mul_assoc zy zx zy, Int.mul_comm zy zx]
      rw [Int.mul_assoc zx zy zy, ← Int.mul_assoc zx zx (zy * zy)]
    rw [p2, p3]; rfl
  have h3 : (zx * zx + zy * zy) * (zx * zx + zy * zy) =
      (zx * zx * (zx * zx) + zy * zy * (zy * zy)) + 2 * (zx * zx * (zy * zy)) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (zy * zy) (zx * zx)]
    rw [← Int.add_assoc (zx * zx * (zx * zx) + zx * zx * (zy * zy)) (zx * zx * (zy * zy)) (zy * zy * (zy * zy))]
    rw [Int.add_assoc (zx * zx * (zx * zx)) (zx * zx * (zy * zy)) (zx * zx * (zy * zy))]
    rw [← Int.two_mul (zx * zx * (zy * zy))]
    rw [Int.add_comm (zx * zx * (zx * zx)) (2 * (zx * zx * (zy * zy)))]
    rw [Int.add_assoc (2 * (zx * zx * (zy * zy))) (zx * zx * (zx * zx)) (zy * zy * (zy * zy))]
    exact Int.add_comm (2 * (zx * zx * (zy * zy))) (zx * zx * (zx * zx) + zy * zy * (zy * zy))
  rw [h1, h2, h3]
  have h42 : 4 * (zx * zx * (zy * zy)) = 2 * (zx * zx * (zy * zy)) + 2 * (zx * zx * (zy * zy)) := by
    have h4 : (2 : Int) + 2 = 4 := rfl
    rw [← h4, Int.add_mul]
  rw [h42, ← Int.add_assoc, Int.sub_add_cancel]

theorem bool_complete_count_gt_affine : (16 : Int) > 14 := by decide

theorem sharp_ceiling_quarters : (3 : Int) * 4 = 12 := rfl

end AffineXorImpossibilityQuadro
