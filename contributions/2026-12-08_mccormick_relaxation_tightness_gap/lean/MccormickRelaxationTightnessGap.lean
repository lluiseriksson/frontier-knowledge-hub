/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11610
  Lüthje & Mitsos — Relaxation-Aware McCormick Envelope Gap Score
  (20 theorems, Init-only).
-/

namespace MccormickRelaxationTightnessGap

def relaxGap (fcc fcv : Int) : Int := fcc - fcv

def mcCvx1 (xl xu x yl yu y : Int) : Int :=
  if xl * y + x * yl - xl * yl <= xu * y + x * yu - xu * yu
  then xu * y + x * yu - xu * yu
  else xl * y + x * yl - xl * yl

def mcCcv1 (xl xu x yl yu y : Int) : Int :=
  if xu * y + x * yl - xu * yl <= xl * y + x * yu - xl * yu
  then xu * y + x * yl - xu * yl
  else xl * y + x * yu - xl * yu

theorem relaxGap_nonneg {fcc fcv : Int} (h : fcv <= fcc) : 0 <= relaxGap fcc fcv :=
  Int.sub_nonneg_of_le h

theorem relaxGap_exact (f : Int) : relaxGap f f = 0 := Int.sub_self f

theorem relaxGap_mono_cc {c1 c2 cv : Int} (h : c1 <= c2) :
    relaxGap c1 cv <= relaxGap c2 cv :=
  Int.sub_le_sub_right h cv

theorem relaxGap_anti_cv {cc v1 v2 : Int} (h : v1 <= v2) :
    relaxGap cc v2 <= relaxGap cc v1 :=
  Int.sub_le_sub_left h cc

theorem relaxGap_shift (fcc fcv s : Int) :
    relaxGap (fcc + s) (fcv + s) = relaxGap fcc fcv :=
  Int.add_sub_add_right fcc s fcv

theorem relaxGap_sum_nonneg {c1 v1 c2 v2 : Int} (h1 : v1 <= c1) (h2 : v2 <= c2) :
    0 <= relaxGap c1 v1 + relaxGap c2 v2 :=
  Int.add_nonneg (relaxGap_nonneg h1) (relaxGap_nonneg h2)

theorem mc_cvx_term1_le {x y xl yl : Int} (hx : xl <= x) (hy : yl <= y) :
    xl * y + x * yl - xl * yl <= x * y := by
  have h1 : 0 <= (x - xl) * (y - yl) :=
    Int.mul_nonneg (Int.sub_nonneg_of_le hx) (Int.sub_nonneg_of_le hy)
  rw [@Int.sub_eq_add_neg x xl, Int.add_mul x (-xl) (y - yl)] at h1
  rw [Int.mul_sub x y yl, Int.neg_mul, Int.mul_sub xl y yl] at h1
  rw [@Int.sub_eq_add_neg (x * y) (x * yl), @Int.sub_eq_add_neg (xl * y) (xl * yl)] at h1
  rw [Int.neg_add, Int.neg_neg] at h1
  have hid : (x * y + -(x * yl)) + (-(xl * y) + xl * yl) = x * y - (xl * y + x * yl - xl * yl) := by
    rw [@Int.sub_eq_add_neg (xl * y + x * yl) (xl * yl), @Int.sub_eq_add_neg (x * y) _]
    rw [Int.neg_add, Int.neg_add, Int.neg_neg]
    rw [Int.add_comm (-(xl * y)) (-(x * yl))]
    rw [Int.add_assoc (-(x * yl)) (-(xl * y)) (xl * yl), <- Int.add_assoc (x * y) (-(x * yl)) (-(xl * y) + xl * yl)]
  rw [hid] at h1
  exact Int.le_of_sub_nonneg h1

theorem mc_cvx_term2_le {x y xu yu : Int} (hx : x <= xu) (hy : y <= yu) :
    xu * y + x * yu - xu * yu <= x * y := by
  have h1 : 0 <= (xu - x) * (yu - y) :=
    Int.mul_nonneg (Int.sub_nonneg_of_le hx) (Int.sub_nonneg_of_le hy)
  rw [@Int.sub_eq_add_neg xu x, Int.add_mul xu (-x) (yu - y)] at h1
  rw [Int.mul_sub xu yu y, Int.neg_mul, Int.mul_sub x yu y] at h1
  rw [@Int.sub_eq_add_neg (xu * yu) (xu * y), @Int.sub_eq_add_neg (x * yu) (x * y)] at h1
  rw [Int.neg_add, Int.neg_neg] at h1
  have hid : (xu * yu + -(xu * y)) + (-(x * yu) + x * y) = x * y - (xu * y + x * yu - xu * yu) := by
    rw [@Int.sub_eq_add_neg (xu * y + x * yu) (xu * yu), @Int.sub_eq_add_neg (x * y) _]
    rw [Int.neg_add, Int.neg_add, Int.neg_neg]
    rw [Int.add_comm (-(xu * y)) (-(x * yu)), Int.add_comm (-(x * yu) + -(xu * y)) (xu * yu)]
    rw [Int.add_comm (xu * yu + -(xu * y)) (-(x * yu) + x * y), Int.add_comm (-(x * yu)) (x * y)]
    rw [Int.add_assoc (x * y) (-(x * yu)) (xu * yu + -(xu * y)), Int.add_comm (xu * yu) (-(xu * y))]
    rw [<- Int.add_assoc (-(x * yu)) (-(xu * y)) (xu * yu), <- Int.add_assoc (x * y) (-(x * yu) + -(xu * y)) (xu * yu)]
    rw [Int.add_assoc (x * y) (-(x * yu) + -(xu * y)) (xu * yu), Int.add_comm (-(x * yu) + -(xu * y)) (xu * yu)]
  rw [hid] at h1
  exact Int.le_of_sub_nonneg h1

theorem mcCvx1_le_prod {xl xu x yl yu y : Int}
    (hx1 : xl <= x) (hx2 : x <= xu) (hy1 : yl <= y) (hy2 : y <= yu) :
    mcCvx1 xl xu x yl yu y <= x * y := by
  unfold mcCvx1
  split
  · exact mc_cvx_term2_le hx2 hy2
  · exact mc_cvx_term1_le hx1 hy1

theorem mc_ccv_term1_ge {x y xl xu yl yu : Int}
    (hx : x <= xu) (hy : yl <= y) (_hxl : xl <= x) (_hyu : y <= yu) :
    x * y <= xu * y + x * yl - xu * yl := by
  have h1 : 0 <= (xu - x) * (y - yl) :=
    Int.mul_nonneg (Int.sub_nonneg_of_le hx) (Int.sub_nonneg_of_le hy)
  rw [@Int.sub_eq_add_neg xu x, Int.add_mul xu (-x) (y - yl)] at h1
  rw [Int.mul_sub xu y yl, Int.neg_mul, Int.mul_sub x y yl] at h1
  rw [@Int.sub_eq_add_neg (xu * y) (xu * yl), @Int.sub_eq_add_neg (x * y) (x * yl)] at h1
  rw [Int.neg_add, Int.neg_neg] at h1
  have hid : (xu * y + -(xu * yl)) + (-(x * y) + x * yl) = (xu * y + x * yl - xu * yl) - x * y := by
    rw [@Int.sub_eq_add_neg (xu * y + x * yl) (xu * yl), @Int.sub_eq_add_neg _ (x * y)]
    rw [Int.add_assoc (xu * y) (x * yl) (-(xu * yl)), Int.add_comm (x * yl) (-(xu * yl))]
    rw [<- Int.add_assoc (xu * y) (-(xu * yl)) (x * yl), Int.add_assoc (xu * y + -(xu * yl)) (x * yl) (-(x * y))]
    rw [Int.add_comm (x * yl) (-(x * y))]
  rw [hid] at h1
  exact Int.le_of_sub_nonneg h1

theorem mc_ccv_term2_ge {x y xl yu : Int} (hx : xl <= x) (hy : y <= yu) :
    x * y <= xl * y + x * yu - xl * yu := by
  have h1 : 0 <= (x - xl) * (yu - y) :=
    Int.mul_nonneg (Int.sub_nonneg_of_le hx) (Int.sub_nonneg_of_le hy)
  rw [@Int.sub_eq_add_neg x xl, Int.add_mul x (-xl) (yu - y)] at h1
  rw [Int.mul_sub x yu y, Int.neg_mul, Int.mul_sub xl yu y] at h1
  rw [@Int.sub_eq_add_neg (x * yu) (x * y), @Int.sub_eq_add_neg (xl * yu) (xl * y)] at h1
  rw [Int.neg_add, Int.neg_neg] at h1
  have hid : (x * yu + -(x * y)) + (-(xl * yu) + xl * y) = (xl * y + x * yu - xl * yu) - x * y := by
    rw [@Int.sub_eq_add_neg (xl * y + x * yu) (xl * yu), @Int.sub_eq_add_neg _ (x * y)]
    rw [Int.add_comm (xl * y) (x * yu), Int.add_assoc (x * yu) (xl * y) (-(xl * yu))]
    rw [Int.add_assoc (x * yu) (xl * y + -(xl * yu)) (-(x * y))]
    rw [Int.add_comm (xl * y + -(xl * yu)) (-(x * y)), <- Int.add_assoc (x * yu) (-(x * y)) (xl * y + -(xl * yu))]
    rw [Int.add_comm (xl * y) (-(xl * yu))]
  rw [hid] at h1
  exact Int.le_of_sub_nonneg h1

theorem mcCcv1_ge_prod {xl xu x yl yu y : Int}
    (hx1 : xl <= x) (hx2 : x <= xu) (hy1 : yl <= y) (hy2 : y <= yu) :
    x * y <= mcCcv1 xl xu x yl yu y := by
  unfold mcCcv1
  split
  · exact mc_ccv_term1_ge hx2 hy1 hx1 hy2
  · exact mc_ccv_term2_ge hx1 hy2

theorem mc_envelope_gap_nonneg {xl xu x yl yu y : Int}
    (hx1 : xl <= x) (hx2 : x <= xu) (hy1 : yl <= y) (hy2 : y <= yu) :
    0 <= relaxGap (mcCcv1 xl xu x yl yu y) (mcCvx1 xl xu x yl yu y) :=
  relaxGap_nonneg (Int.le_trans (mcCvx1_le_prod hx1 hx2 hy1 hy2) (mcCcv1_ge_prod hx1 hx2 hy1 hy2))

theorem mc_exact_at_xl (xu yl yu y : Int) (hxu : 0 <= xu) (hyl : yl <= y) (hyu : y <= yu) :
    mcCvx1 0 xu 0 yl yu y <= 0 := by
  have h1 := mcCvx1_le_prod (Int.le_refl 0) hxu hyl hyu
  rw [Int.zero_mul] at h1
  exact h1

theorem mc_gap_zero_diag (p : Int) : relaxGap p p = 0 := Int.sub_self p

theorem mc_term1_at_xl (xl yl y : Int) :
    xl * y + xl * yl - xl * yl = xl * y := Int.add_sub_cancel _ _

theorem mc_term1_at_yl (xl x yl : Int) :
    xl * yl + x * yl - xl * yl = x * yl := by
  rw [Int.add_comm (xl * yl) (x * yl), Int.add_sub_cancel]

theorem relaxGap_sample : relaxGap 8 2 = 6 := rfl

theorem mcCvx1_sample : mcCvx1 (-1) 2 1 1 4 2 = 0 := rfl

theorem mcCcv1_sample : mcCcv1 (-1) 2 1 1 4 2 = 3 := rfl

end MccormickRelaxationTightnessGap
