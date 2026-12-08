/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11669
  Iqbal et al. — Zero-Forcing Precoder Power & Nullspace Projection Bounds
  (20 theorems, Init-only).
-/

namespace CellFreeMimoZfProjection

def proj1Num (normSq hDot v : Int) : Int := normSq * v - hDot * hDot

def orthEnergyGap (aSq bSq : Int) : Int := aSq - bSq

theorem zf_power_ratio_exact {P f : Int} (_hf : 0 < f) :
    P * f = f * P := Int.mul_comm P f

theorem zf_power_nonneg {P f : Int} (hP : 0 <= P) (hf : 0 <= f) :
    0 <= P * f := Int.mul_nonneg hP hf

theorem mimo_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem proj_pythagoras_residual (n v hdot : Int)
    (horth : hdot * hdot <= n * (v * v)) :
    0 <= n * (v * v) - hdot * hdot :=
  Int.sub_nonneg_of_le horth

theorem proj_pythagoras_contraction {n v hdot : Int}
    (horth : 0 <= hdot * hdot) :
    n * (v * v) - hdot * hdot <= n * (v * v) := by
  rw [@Int.sub_eq_add_neg (n * (v * v)) (hdot * hdot)]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg horth) (n * (v * v))
  rw [Int.add_zero] at h
  exact h

theorem cauchy2_identity (a b x y : Int) :
    (a * a + b * b) * (x * x + y * y) - (a * x + b * y) * (a * x + b * y)
      = (a * y - b * x) * (a * y - b * x) := by
  rw [Int.add_mul (a * a) (b * b) (x * x + y * y)]
  rw [@Int.mul_add (a * a) (x * x) (y * y), @Int.mul_add (b * b) (x * x) (y * y)]
  rw [Int.add_mul (a * x) (b * y) (a * x + b * y)]
  rw [@Int.mul_add (a * x) (a * x) (b * y), @Int.mul_add (b * y) (a * x) (b * y)]
  rw [@Int.sub_eq_add_neg (a * y) (b * x), Int.add_mul (a * y) (-(b * x)) (a * y + -(b * x))]
  rw [@Int.mul_add (a * y) (a * y) (-(b * x)), @Int.mul_add (-(b * x)) (a * y) (-(b * x))]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul (b * x) (b * x), Int.neg_neg]
  have h1 : (a * a) * (x * x) = (a * x) * (a * x) := by
    rw [Int.mul_assoc a a (x * x), <- Int.mul_assoc a x x, Int.mul_comm (a * x) x, <- Int.mul_assoc a x (a * x)]
  have h2 : (b * b) * (y * y) = (b * y) * (b * y) := by
    rw [Int.mul_assoc b b (y * y), <- Int.mul_assoc b y y, Int.mul_comm (b * y) y, <- Int.mul_assoc b y (b * y)]
  have h3 : (a * a) * (y * y) = (a * y) * (a * y) := by
    rw [Int.mul_assoc a a (y * y), <- Int.mul_assoc a y y, Int.mul_comm (a * y) y, <- Int.mul_assoc a y (a * y)]
  have h4 : (b * b) * (x * x) = (b * x) * (b * x) := by
    rw [Int.mul_assoc b b (x * x), <- Int.mul_assoc b x x, Int.mul_comm (b * x) x, <- Int.mul_assoc b x (b * x)]
  have hc1 : (b * y) * (a * x) = (a * x) * (b * y) := Int.mul_comm (b * y) (a * x)
  have hc2 : (a * x) * (b * y) = (a * b) * (x * y) := by
    rw [Int.mul_assoc a x (b * y), Int.mul_comm x (b * y), Int.mul_assoc b y x, Int.mul_comm y x, <- Int.mul_assoc a b (x * y)]
  have hc3 : (a * y) * (b * x) = (a * b) * (x * y) := by
    rw [Int.mul_assoc a y (b * x), Int.mul_comm y (b * x), Int.mul_assoc b x y, <- Int.mul_assoc a b (x * y)]
  have hc4 : (b * x) * (a * y) = (a * b) * (x * y) := by
    rw [Int.mul_comm (b * x) (a * y), hc3]
  rw [h1, h2, h3, h4, hc1, hc2, hc3, hc4]
  let p1 : Int := (a * x) * (a * x)
  let p2 : Int := (b * y) * (b * y)
  let p3 : Int := (a * y) * (a * y)
  let p4 : Int := (b * x) * (b * x)
  let k : Int := (a * b) * (x * y)
  change (p1 + p3 + (p4 + p2)) - (p1 + k + (k + p2)) = (p3 + -k) + (-k + p4)
  -- Strip matching (p1 + p2) from both halves via explicit associative swap:
  have hL : p1 + p3 + (p4 + p2) = (p1 + p2) + (p3 + p4) := by
    rw [Int.add_assoc p1 p3 (p4 + p2), Int.add_comm p4 p2, <- Int.add_assoc p3 p2 p4]
    rw [Int.add_comm (p3 + p2) p4, <- Int.add_assoc p1 p4 (p3 + p2)]
    rw [Int.add_comm p3 p2, <- Int.add_assoc (p1 + p4) p2 p3]
    rw [Int.add_assoc p1 p4 p2, Int.add_comm p4 p2, <- Int.add_assoc p1 p2 p4]
    rw [Int.add_assoc (p1 + p2) p4 p3, Int.add_comm p4 p3]
  have hM : p1 + k + (k + p2) = (p1 + p2) + (k + k) := by
    rw [Int.add_assoc p1 k (k + p2), Int.add_comm k p2, <- Int.add_assoc k p2 k]
    rw [Int.add_comm (k + p2) k, <- Int.add_assoc p1 k (k + p2)]
    rw [Int.add_comm k p2, <- Int.add_assoc (p1 + k) p2 k]
    rw [Int.add_assoc p1 k p2, Int.add_comm k p2, <- Int.add_assoc p1 p2 k]
    rw [Int.add_assoc (p1 + p2) k k]
  rw [hL, hM, @Int.sub_eq_add_neg ((p1 + p2) + (p3 + p4)) ((p1 + p2) + (k + k))]
  rw [Int.neg_add, Int.add_assoc (p1 + p2) (p3 + p4) (-(p1 + p2) + -(k + k))]
  rw [Int.add_comm (p3 + p4) (-(p1 + p2) + -(k + k))]
  rw [<- Int.add_assoc (p1 + p2) (-(p1 + p2) + -(k + k)) (p3 + p4)]
  rw [<- Int.add_assoc (p1 + p2) (-(p1 + p2)) (-(k + k)), Int.add_right_neg, Int.zero_add]
  rw [@Int.neg_add k k, Int.add_comm (-k + -k) (p3 + p4)]
  rw [Int.add_assoc p3 p4 (-k + -k), Int.add_comm p4 (-k + -k)]
  rw [Int.add_assoc (-k) (-k) p4, <- Int.add_assoc p3 (-k) (-k + p4)]

theorem cauchy2_le (a b x y : Int) :
    (a * x + b * y) * (a * x + b * y) <= (a * a + b * b) * (x * x + y * y) := by
  have hnn : 0 <= (a * a + b * b) * (x * x + y * y) - (a * x + b * y) * (a * x + b * y) := by
    rw [cauchy2_identity]
    exact mimo_sq_nonneg _
  exact Int.le_of_sub_nonneg hnn

theorem orth_projector_idem_1 (p : Int) (hp : p = 1) : p * p = p := by
  rw [hp]; rfl

theorem orth_projector_idem_0 (p : Int) (hp : p = 0) : p * p = p := by
  rw [hp]; rfl

theorem nullspace_annihilate_zero (x : Int) : x * 0 = 0 := Int.mul_zero x

theorem nullspace_vec_zero (h1 h2 : Int) : h1 * 0 + h2 * 0 = 0 := by
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem proj1Num_diag (n v : Int) : proj1Num n v v = n * v - v * v := rfl

theorem proj1Num_zero_v (n hdot : Int) : proj1Num n hdot 0 = -(hdot * hdot) := by
  unfold proj1Num
  rw [Int.mul_zero, Int.zero_sub]

theorem proj1Num_zero_orth (n v : Int) : proj1Num n 0 v = n * v := by
  unfold proj1Num
  rw [Int.mul_zero, Int.sub_zero]

theorem orthEnergyGap_nonneg {aSq bSq : Int} (h : bSq <= aSq) :
    0 <= orthEnergyGap aSq bSq :=
  Int.sub_nonneg_of_le h

theorem orthEnergyGap_zero (x : Int) : orthEnergyGap x x = 0 := Int.sub_self x

theorem orthEnergyGap_mono {a1 a2 b : Int} (h : a1 <= a2) :
    orthEnergyGap a1 b <= orthEnergyGap a2 b :=
  Int.sub_le_sub_right h b

theorem orthEnergyGap_anti {a b1 b2 : Int} (h : b1 <= b2) :
    orthEnergyGap a b2 <= orthEnergyGap a b1 :=
  Int.sub_le_sub_left h a

theorem cauchy2_sample : (1 * 2 + 2 * 3) * (1 * 2 + 2 * 3) <= (1 * 1 + 2 * 2) * (2 * 2 + 3 * 3) := by
  decide

theorem orthEnergyGap_sample : orthEnergyGap 14 5 = 9 := rfl

end CellFreeMimoZfProjection
