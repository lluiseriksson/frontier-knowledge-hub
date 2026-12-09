/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11110
  Liu et al. — Partial-Coherence Ensemble Intensity vs Coherent Average Bound
  (20 theorems, Init-only).
-/

namespace OamDiffractiveCoherenceBounds

def ensPower2 (x y : Int) : Int := 2 * (x * x + y * y)

def cohPower2 (x y : Int) : Int := (x + y) * (x + y)

def varGap2 (x y : Int) : Int := ensPower2 x y - cohPower2 x y

theorem oam_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem cohPower2_expand (x y : Int) : cohPower2 x y = (x * x + y * y) + 2 * (x * y) := by
  unfold cohPower2
  rw [Int.add_mul x y (x + y), Int.mul_add x x y, Int.mul_add y x y, Int.mul_comm y x]
  rw [Int.add_assoc (x * x) (x * y) (x * y + y * y), <- Int.add_assoc (x * y) (x * y) (y * y)]
  rw [Int.add_comm (x * y + x * y) (y * y), <- Int.add_assoc (x * x) (y * y) (x * y + x * y)]
  rw [<- Int.two_mul (x * y)]

theorem diffSq_expand (x y : Int) : (x - y) * (x - y) = (x * x + y * y) - 2 * (x * y) := by
  rw [Int.sub_mul x y (x - y), Int.mul_sub x x y, Int.mul_sub y x y, Int.mul_comm y x]
  rw [@Int.sub_eq_add_neg (x * x) (x * y), @Int.sub_eq_add_neg (x * y) (y * y)]
  rw [@Int.sub_eq_add_neg (x * x + -(x * y)) (x * y + -(y * y)), @Int.neg_add (x * y) (-(y * y)), Int.neg_neg]
  rw [Int.add_assoc (x * x) (-(x * y)) (-(x * y) + y * y), <- Int.add_assoc (-(x * y)) (-(x * y)) (y * y)]
  rw [Int.add_comm (-(x * y) + -(x * y)) (y * y), <- Int.add_assoc (x * x) (y * y) (-(x * y) + -(x * y))]
  rw [<- @Int.neg_add (x * y) (x * y), <- Int.two_mul (x * y), <- @Int.sub_eq_add_neg (x * x + y * y) (2 * (x * y))]

theorem coh_plus_diff_eq_ens (x y : Int) : (x - y) * (x - y) + cohPower2 x y = ensPower2 x y := by
  rw [diffSq_expand, cohPower2_expand, @Int.sub_eq_add_neg (x * x + y * y) (2 * (x * y))]
  rw [Int.add_comm (x * x + y * y) (2 * (x * y))]
  rw [Int.add_assoc (x * x + y * y) (-(2 * (x * y))) (2 * (x * y) + (x * x + y * y))]
  rw [<- Int.add_assoc (-(2 * (x * y))) (2 * (x * y)) (x * x + y * y), Int.add_left_neg, Int.zero_add]
  unfold ensPower2
  rw [<- Int.two_mul (x * x + y * y)]

theorem varGap2_eq_diff_sq (x y : Int) : varGap2 x y = (x - y) * (x - y) := by
  unfold varGap2
  rw [<- coh_plus_diff_eq_ens x y, Int.add_sub_cancel]

theorem varGap2_nonneg (x y : Int) : 0 <= varGap2 x y := by
  rw [varGap2_eq_diff_sq]
  exact oam_sq_nonneg (x - y)

theorem cohPower2_le_ensPower2 (x y : Int) : cohPower2 x y <= ensPower2 x y :=
  Int.le_of_sub_nonneg (varGap2_nonneg x y)

theorem varGap2_eq_zero_of_eq (x : Int) : varGap2 x x = 0 := by
  rw [varGap2_eq_diff_sq, Int.sub_self, Int.mul_zero]

theorem varGap2_symm (x y : Int) : varGap2 y x = varGap2 x y := by
  unfold varGap2 ensPower2 cohPower2
  rw [Int.add_comm (y * y) (x * x), Int.add_comm y x]

theorem ensPower2_symm (x y : Int) : ensPower2 y x = ensPower2 x y := by
  unfold ensPower2
  rw [Int.add_comm (y * y) (x * x)]

theorem cohPower2_symm (x y : Int) : cohPower2 y x = cohPower2 x y := by
  unfold cohPower2
  rw [Int.add_comm y x]

theorem ensPower2_nonneg (x y : Int) : 0 <= ensPower2 x y := by
  unfold ensPower2
  exact Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.add_nonneg (oam_sq_nonneg x) (oam_sq_nonneg y))

theorem cohPower2_nonneg (x y : Int) : 0 <= cohPower2 x y := by
  unfold cohPower2
  exact oam_sq_nonneg (x + y)

theorem ensPower2_scale (k x y : Int) : ensPower2 (k * x) (k * y) = k * k * ensPower2 x y := by
  unfold ensPower2
  have hk : forall z : Int, (k * z) * (k * z) = k * k * (z * z) := by
    intro z
    rw [Int.mul_assoc k z (k * z), Int.mul_comm z (k * z), Int.mul_assoc k z z, <- Int.mul_assoc k k (z * z)]
  rw [hk x, hk y, <- Int.mul_add (k * k) (x * x) (y * y)]
  rw [<- Int.mul_assoc 2 (k * k) (x * x + y * y), Int.mul_comm 2 (k * k), Int.mul_assoc (k * k) 2 (x * x + y * y)]

theorem cohPower2_scale (k x y : Int) : cohPower2 (k * x) (k * y) = k * k * cohPower2 x y := by
  unfold cohPower2
  rw [<- Int.mul_add k x y]
  rw [Int.mul_assoc k (x + y) (k * (x + y)), Int.mul_comm (x + y) (k * (x + y))]
  rw [Int.mul_assoc k (x + y) (x + y), <- Int.mul_assoc k k ((x + y) * (x + y))]

theorem varGap2_scale (k x y : Int) : varGap2 (k * x) (k * y) = k * k * varGap2 x y := by
  unfold varGap2
  rw [ensPower2_scale, cohPower2_scale, <- Int.mul_sub (k * k) (ensPower2 x y) (cohPower2 x y)]

theorem varGap2_even_both (x y : Int) : varGap2 (-x) (-y) = varGap2 x y := by
  unfold varGap2 ensPower2 cohPower2
  rw [Int.neg_mul_neg x x, Int.neg_mul_neg y y, <- @Int.neg_add x y, Int.neg_mul_neg (x + y) (x + y)]

theorem varGap2_anti_sign (x : Int) : varGap2 x (-x) = 4 * (x * x) := by
  unfold varGap2 ensPower2 cohPower2
  rw [Int.neg_mul_neg, Int.add_right_neg, Int.zero_mul, Int.sub_zero]
  rw [<- Int.two_mul (x * x), <- Int.mul_assoc 2 2 (x * x)]
  rfl

theorem ensPower2_diag (x : Int) : ensPower2 x x = 4 * (x * x) := by
  unfold ensPower2
  rw [<- Int.two_mul (x * x), <- Int.mul_assoc 2 2 (x * x)]
  rfl

theorem cohPower2_diag (x : Int) : cohPower2 x x = 4 * (x * x) := by
  unfold cohPower2
  rw [<- Int.two_mul x, Int.mul_assoc 2 x (2 * x), Int.mul_comm x (2 * x), Int.mul_assoc 2 x x, <- Int.mul_assoc 2 2 (x * x)]
  rfl

end OamDiffractiveCoherenceBounds
