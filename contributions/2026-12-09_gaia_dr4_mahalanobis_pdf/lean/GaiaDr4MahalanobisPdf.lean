/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10982
  Wu, Huang & Zhang — Gaia DR4 Bivariate Proper-Motion Mahalanobis Schur Positivity
  (20 theorems, Init-only).
-/

namespace GaiaDr4MahalanobisPdf

def mahNum (x y r s : Int) : Int :=
  s * s * (x * x) - 2 * r * s * (x * y) + s * s * (y * y)

def mahSchur (x y r s : Int) : Int :=
  (s * x - r * y) * (s * x - r * y) + (s * s - r * r) * (y * y)

theorem gd_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem gd_sq_zero_eq {x : Int} (hx : x * x = 0) : x = 0 := by
  match x with
  | Int.ofNat 0 => rfl
  | Int.ofNat (k + 1) =>
    have h0 : Int.ofNat ((k + 1) * (k + 1)) = Int.ofNat 0 := hx
    cases h0
  | Int.negSucc k =>
    have hns : Int.negSucc k * Int.negSucc k = Int.ofNat ((k + 1) * (k + 1)) := rfl
    rw [hns] at hx
    cases hx

theorem mahSchur_eq_mahNum (x y r s : Int) : mahSchur x y r s = mahNum x y r s := by
  unfold mahSchur mahNum
  have hs : forall a b : Int, (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
    intro a b
    rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
    rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
    rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
    rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
    rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
    rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]
  rw [hs (s * x) (r * y), Int.sub_mul (s * s) (r * r) (y * y)]
  have hf : forall u v : Int, (u * v) * (u * v) = (u * u) * (v * v) := by
    intro u v
    rw [Int.mul_assoc u v (u * v), Int.mul_comm v (u * v), Int.mul_assoc u v v, <- Int.mul_assoc u u (v * v)]
  have hcr : 2 * ((s * x) * (r * y)) = 2 * r * s * (x * y) := by
    rw [<- Int.mul_assoc (s * x) r y, Int.mul_assoc s x r, Int.mul_comm x r, <- Int.mul_assoc s r x]
    rw [Int.mul_comm s r, Int.mul_assoc (r * s) x y, <- Int.mul_assoc 2 (r * s) (x * y), <- Int.mul_assoc 2 r s]
  rw [hf s x, hf r y, hcr]
  have hcancel : forall a b c d : Int, ((a + c) - b) + (d - c) = (a - b) + d := by
    intro a b c d
    rw [@Int.sub_eq_add_neg (a + c) b, @Int.sub_eq_add_neg d c, @Int.sub_eq_add_neg a b]
    rw [Int.add_assoc a c (-b), Int.add_comm c (-b), <- Int.add_assoc a (-b) c]
    rw [Int.add_comm d (-c), Int.add_assoc (a + -b) c (-c + d)]
    rw [<- Int.add_assoc c (-c) d, Int.add_right_neg, Int.zero_add]
  exact hcancel (s * s * (x * x)) (2 * r * s * (x * y)) (r * r * (y * y)) (s * s * (y * y))

theorem mahNum_nonneg {x y r s : Int} (hcorr : r * r <= s * s) : 0 <= mahNum x y r s := by
  rw [<- mahSchur_eq_mahNum]
  unfold mahSchur
  exact Int.add_nonneg (gd_sq_nonneg _) (Int.mul_nonneg (Int.sub_nonneg_of_le hcorr) (gd_sq_nonneg y))

theorem mahSchur_nonneg {x y r s : Int} (hcorr : r * r <= s * s) : 0 <= mahSchur x y r s := by
  rw [mahSchur_eq_mahNum]
  exact mahNum_nonneg hcorr

theorem mahNum_comm_xy (x y r s : Int) : mahNum y x r s = mahNum x y r s := by
  unfold mahNum
  rw [Int.mul_comm y x]
  rw [@Int.sub_eq_add_neg (s * s * (y * y)) (2 * r * s * (x * y)), @Int.sub_eq_add_neg (s * s * (x * x)) (2 * r * s * (x * y))]
  rw [Int.add_assoc (s * s * (y * y)) (-(2 * r * s * (x * y))) (s * s * (x * x))]
  rw [Int.add_comm (-(2 * r * s * (x * y))) (s * s * (x * x)), <- Int.add_assoc (s * s * (y * y)) (s * s * (x * x)) (-(2 * r * s * (x * y)))]
  rw [Int.add_comm (s * s * (y * y)) (s * s * (x * x)), Int.add_assoc (s * s * (x * x)) (s * s * (y * y)) (-(2 * r * s * (x * y)))]
  rw [Int.add_comm (s * s * (y * y)) (-(2 * r * s * (x * y))), <- Int.add_assoc (s * s * (x * x)) (-(2 * r * s * (x * y))) (s * s * (y * y))]

theorem mahNum_even (x y r s : Int) : mahNum (-x) (-y) r s = mahNum x y r s := by
  unfold mahNum
  rw [Int.neg_mul_neg x x, Int.neg_mul_neg x y, Int.neg_mul_neg y y]

theorem mahNum_zero_corr (x y s : Int) : mahNum x y 0 s = s * s * (x * x + y * y) := by
  unfold mahNum
  rw [Int.mul_zero, Int.zero_mul, Int.zero_mul, Int.sub_zero, <- Int.mul_add (s * s) (x * x) (y * y)]

theorem mahNum_origin (r s : Int) : mahNum 0 0 r s = 0 := by
  unfold mahNum
  rw [Int.mul_zero 0, Int.mul_zero (s * s), Int.mul_zero (2 * r * s), Int.sub_self, Int.add_zero]

theorem mahNum_ge_schur_tail {x y r s : Int} :
    (s * s - r * r) * (y * y) <= mahNum x y r s := by
  rw [<- mahSchur_eq_mahNum]
  unfold mahSchur
  have h := Int.add_le_add_right (gd_sq_nonneg (s * x - r * y)) ((s * s - r * r) * (y * y))
  rw [Int.zero_add] at h
  exact h

theorem mahNum_ge_schur_head {x y r s : Int} (hcorr : r * r <= s * s) :
    (s * x - r * y) * (s * x - r * y) <= mahNum x y r s := by
  rw [<- mahSchur_eq_mahNum]
  unfold mahSchur
  have h := Int.add_le_add_left (Int.mul_nonneg (Int.sub_nonneg_of_le hcorr) (gd_sq_nonneg y)) ((s * x - r * y) * (s * x - r * y))
  rw [Int.add_zero] at h
  exact h

theorem mahNum_zero_implies_origin {x y r s : Int} (hcorr : r * r < s * s) (hs : 0 < s)
    (hz : mahNum x y r s = 0) : x = 0 /\ y = 0 := by
  have hle := mahNum_ge_schur_tail (x := x) (y := y) (r := r) (s := s)
  rw [hz] at hle
  have hnn := Int.mul_nonneg (Int.sub_nonneg_of_le (Int.le_of_lt hcorr)) (gd_sq_nonneg y)
  have htail0 : (s * s - r * r) * (y * y) = 0 := Int.le_antisymm hle hnn
  have hySq0 : y * y = 0 := by
    match Int.mul_eq_zero.mp htail0 with
    | Or.inl hd => exact False.elim (Int.lt_irrefl 0 (hd ▸ Int.sub_pos.mpr hcorr))
    | Or.inr hy => exact hy
  have hy0 : y = 0 := gd_sq_zero_eq hySq0
  have hh := mahNum_ge_schur_head (x := x) (y := y) (r := r) (s := s) (Int.le_of_lt hcorr)
  rw [hz] at hh
  have hsx0 : (s * x - r * y) * (s * x - r * y) = 0 := Int.le_antisymm hh (gd_sq_nonneg _)
  have hsxy0 : s * x - r * y = 0 := gd_sq_zero_eq hsx0
  rw [hy0, Int.mul_zero, Int.sub_zero] at hsxy0
  have hx0 : x = 0 := by
    match Int.mul_eq_zero.mp hsxy0 with
    | Or.inl hs0 => exact False.elim (Int.lt_irrefl 0 (hs0 ▸ hs))
    | Or.inr hx => exact hx
  exact And.intro hx0 hy0

theorem mahNum_scale_xy (k x y r s : Int) :
    mahNum (k * x) (k * y) r s = k * k * mahNum x y r s := by
  unfold mahNum
  have hf : forall a b : Int, (k * a) * (k * b) = k * k * (a * b) := by
    intro a b
    rw [Int.mul_assoc k a (k * b), Int.mul_comm a (k * b), Int.mul_assoc k b a, Int.mul_comm b a]
    rw [<- Int.mul_assoc k k (a * b)]
  rw [hf x x, hf x y, hf y y]
  rw [<- Int.mul_assoc (s * s) (k * k) (x * x), Int.mul_comm (s * s) (k * k), Int.mul_assoc (k * k) (s * s) (x * x)]
  rw [<- Int.mul_assoc (2 * r * s) (k * k) (x * y), Int.mul_comm (2 * r * s) (k * k), Int.mul_assoc (k * k) (2 * r * s) (x * y)]
  rw [<- Int.mul_assoc (s * s) (k * k) (y * y), Int.mul_comm (s * s) (k * k), Int.mul_assoc (k * k) (s * s) (y * y)]
  rw [<- Int.mul_sub (k * k) _ _, <- Int.mul_add (k * k) _ _]

theorem mahNum_flip_rho (x y r s : Int) : mahNum x (-y) (-r) s = mahNum x y r s := by
  unfold mahNum
  rw [Int.neg_mul_neg y y, Int.mul_neg x y, Int.mul_neg (2 * (-r) * s) (x * y)]
  rw [Int.mul_neg 2 r, Int.neg_mul (2 * r) s, Int.neg_mul (2 * r * s) (x * y), Int.neg_neg]

theorem mahNum_flip_x_rho (x y r s : Int) : mahNum (-x) y (-r) s = mahNum x y r s := by
  unfold mahNum
  rw [Int.neg_mul_neg x x, Int.neg_mul x y, Int.mul_neg (2 * (-r) * s) (x * y)]
  rw [Int.mul_neg 2 r, Int.neg_mul (2 * r) s, Int.neg_mul (2 * r * s) (x * y), Int.neg_neg]

theorem mahNum_diag_xy (x r s : Int) : mahNum x x r s = (2 * (s * s - r * s)) * (x * x) := by
  unfold mahNum
  rw [Int.mul_assoc 2 (s * s - r * s) (x * x), Int.sub_mul (s * s) (r * s) (x * x), Int.mul_sub 2 (s * s * (x * x)) (r * s * (x * x))]
  rw [Int.two_mul (s * s * (x * x)), <- Int.mul_assoc 2 (r * s) (x * x), <- Int.mul_assoc 2 r s]
  rw [@Int.sub_eq_add_neg (s * s * (x * x)) (2 * r * s * (x * x)), @Int.sub_eq_add_neg (s * s * (x * x) + s * s * (x * x)) (2 * r * s * (x * x))]
  rw [Int.add_assoc (s * s * (x * x)) (-(2 * r * s * (x * x))) (s * s * (x * x))]
  rw [Int.add_comm (-(2 * r * s * (x * x))) (s * s * (x * x)), <- Int.add_assoc (s * s * (x * x)) (s * s * (x * x)) (-(2 * r * s * (x * x)))]

theorem mahNum_diag_nonneg {x r s : Int} (h : r * s <= s * s) : 0 <= mahNum x x r s := by
  rw [mahNum_diag_xy]
  exact Int.mul_nonneg (Int.mul_nonneg (by decide) (Int.sub_nonneg_of_le h)) (gd_sq_nonneg x)

theorem mahNum_anti_diag (x r s : Int) : mahNum x (-x) r s = (2 * (s * s + r * s)) * (x * x) := by
  have h := mahNum_diag_xy x (-r) s
  have hf := mahNum_flip_rho x x (-r) s
  rw [Int.neg_neg] at hf
  rw [hf, h, Int.neg_mul r s, @Int.sub_eq_add_neg (s * s) (-(r * s)), Int.neg_neg]

theorem mahNum_scale_rs (k x y r s : Int) :
    mahNum x y (k * r) (k * s) = k * k * mahNum x y r s := by
  have h1 : mahNum x y (k * r) (k * s) = mahSchur x y (k * r) (k * s) := (mahSchur_eq_mahNum _ _ _ _).symm
  rw [h1]
  unfold mahSchur
  have hf1 : (k * s) * x - (k * r) * y = k * (s * x - r * y) := by
    rw [Int.mul_assoc k s x, Int.mul_assoc k r y, <- Int.mul_sub k (s * x) (r * y)]
  have hf2 : (k * s) * (k * s) - (k * r) * (k * r) = k * k * (s * s - r * r) := by
    have hk : forall a : Int, (k * a) * (k * a) = k * k * (a * a) := by
      intro a
      rw [Int.mul_assoc k a (k * a), Int.mul_comm a (k * a), Int.mul_assoc k a a, <- Int.mul_assoc k k (a * a)]
    rw [hk s, hk r, <- Int.mul_sub (k * k) (s * s) (r * r)]
  rw [hf1, hf2]
  have hsq : (k * (s * x - r * y)) * (k * (s * x - r * y)) = k * k * ((s * x - r * y) * (s * x - r * y)) := by
    rw [Int.mul_assoc k (s * x - r * y) _, Int.mul_comm (s * x - r * y) (k * _), Int.mul_assoc k _ _, <- Int.mul_assoc k k _]
  rw [hsq, Int.mul_assoc (k * k) (s * s - r * r) (y * y), <- Int.mul_add (k * k) _ _, <- mahSchur_eq_mahNum]
  rfl

theorem mahNum_pos_unit (x y : Int) : 0 <= mahNum x y 0 1 := by
  rw [mahNum_zero_corr, Int.mul_one, Int.one_mul]
  exact Int.add_nonneg (gd_sq_nonneg x) (gd_sq_nonneg y)

end GaiaDr4MahalanobisPdf
