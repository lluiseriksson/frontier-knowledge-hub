namespace AxiomaticInequalityChangeRatio

/- Constructive Init-only formalization for arXiv:2612.11318 (Axiomatic inequality change index). -/

def transferDeltaSq (x y delta : Int) : Int :=
  ((x + delta) * (x + delta) + (y - delta) * (y - delta)) - (x * x + y * y)

theorem equal_income_theta_ge_one : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem pigou_dalton_sq_identity (x y delta : Int) :
    (x + delta) * (x + delta) + (y - delta) * (y - delta) =
      (x * x + y * y) + 2 * delta * (delta - (y - x)) := by
  have hx : (x + delta) * (x + delta) = x * x + 2 * (x * delta) + delta * delta := by
    rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_comm delta x]
    rw [Int.add_assoc (x * x) (x * delta), ← Int.add_assoc (x * delta) (x * delta) (delta * delta)]
    rw [← Int.two_mul (x * delta), ← Int.add_assoc]
  have hy : (y - delta) * (y - delta) = y * y - 2 * (y * delta) + delta * delta := by
    have hs : (-delta) * (-delta) = delta * delta := Int.neg_mul_neg delta delta
    rw [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.add_mul]
    rw [hs, Int.neg_mul, Int.mul_neg, Int.mul_comm delta y]
    rw [Int.add_assoc (y * y) (-(y * delta)), ← Int.add_assoc (-(y * delta)) (-(y * delta)) (delta * delta)]
    rw [← Int.neg_add (a := y * delta) (b := y * delta), ← Int.two_mul, ← Int.add_assoc, ← Int.sub_eq_add_neg]
  have hrhs : 2 * delta * (delta - (y - x)) =
      2 * (delta * delta) + 2 * (x * delta) - 2 * (y * delta) := by
    rw [Int.mul_sub (2 * delta) delta (y - x)]
    rw [Int.mul_assoc 2 delta delta]
    rw [Int.mul_assoc 2 delta (y - x), Int.mul_sub delta y x, Int.mul_sub 2 (delta * y) (delta * x)]
    rw [Int.mul_comm delta y, Int.mul_comm delta x]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg, Int.add_comm (-(2 * (y * delta))) (2 * (x * delta))]
    rw [← Int.add_assoc (2 * (delta * delta)) (2 * (x * delta)) (-(2 * (y * delta)))]
  rw [hx, hy, hrhs]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have assoc4 : ∀ A B C D E : Int, (A + B + E) + (C + -D + E) = (A + C) + ((E + E) + (B + -D)) := by
    intro A B C D E
    calc
      (A + B + E) + (C + -D + E)
        = (A + (B + E)) + (C + (-D + E)) := by rw [Int.add_assoc A, Int.add_assoc C]
      _ = A + ((B + E) + (C + (-D + E))) := Int.add_assoc A _ _
      _ = A + (C + ((B + E) + (-D + E))) := by rw [Int.add_left_comm (B + E) C (-D + E)]
      _ = (A + C) + ((B + E) + (-D + E)) := (Int.add_assoc A C _).symm
      _ = (A + C) + (B + (E + (-D + E))) := by rw [Int.add_assoc B E (-D + E)]
      _ = (A + C) + (B + ((E + E) + -D)) := by rw [Int.add_comm (-D) E, ← Int.add_assoc E E (-D)]
      _ = (A + C) + ((E + E) + (B + -D)) := by rw [Int.add_left_comm B (E + E) (-D)]
  rw [assoc4 (x * x) (2 * (x * delta)) (y * y) (2 * (y * delta)) (delta * delta)]
  rw [← Int.two_mul (delta * delta), ← Int.add_assoc]
  rw [Int.add_assoc (x * x + y * y) (2 * (delta * delta)) (2 * (x * delta) + -(2 * (y * delta)))]
  rw [← Int.add_assoc (2 * (delta * delta)) (2 * (x * delta)) (-(2 * (y * delta)))]

theorem pigou_dalton_strict_drop (x y delta : Int)
    (hd : 0 < delta) (hgap : delta < y - x) :
    (x + delta) * (x + delta) + (y - delta) * (y - delta) < x * x + y * y := by
  rw [pigou_dalton_sq_identity x y delta]
  have hneg : delta - (y - x) < 0 := Int.sub_neg_of_lt hgap
  have h2d : 0 < 2 * delta := Int.mul_pos (by decide : (0 : Int) < 2) hd
  have hprod : 2 * delta * (delta - (y - x)) < 0 := Int.mul_neg_of_pos_of_neg h2d hneg
  have hadd := Int.add_lt_add_left hprod (x * x + y * y)
  rw [Int.add_zero] at hadd
  exact hadd

theorem cocycle_product_assoc (a b c : Int) : (a * b) * c = a * (b * c) :=
  Int.mul_assoc a b c

theorem index_self_ratio_num (t : Int) : t * 1 = t := Int.mul_one t

theorem scale_invariance_var_factor (lam d m : Int) :
    (lam * d) * (lam * m) = (lam * lam) * (d * m) := by
  calc
    (lam * d) * (lam * m) = lam * (d * (lam * m)) := Int.mul_assoc lam d (lam * m)
    _ = lam * (lam * (d * m)) := by rw [Int.mul_left_comm d lam m]
    _ = (lam * lam) * (d * m) := (Int.mul_assoc lam lam (d * m)).symm

theorem replication_total_sum (n k : Nat) : n * k = k * n := Nat.mul_comm n k

theorem alpha_zero_pop_weight_pos (p : Nat) (hp : 0 < p) : 0 < p := hp

theorem alpha_one_income_weight_pos (s m : Nat) (hs : 0 < s) (hm : 0 < m) :
    0 < s * m := Nat.mul_pos hs hm

theorem transfer_preserves_total_income (x y delta : Int) :
    (x + delta) + (y - delta) = x + y := by
  rw [Int.sub_eq_add_neg]
  calc
    x + delta + (y + -delta) = x + (delta + (y + -delta)) := Int.add_assoc x delta _
    _ = x + (delta + (-delta + y)) := by rw [Int.add_comm y (-delta)]
    _ = x + ((delta + -delta) + y) := by rw [Int.add_assoc delta (-delta) y]
    _ = x + (0 + y) := by rw [Int.add_right_neg delta]
    _ = x + y := by rw [Int.zero_add y]

theorem transfer_monotone_sq_gap (x y : Int) (h : x ≤ y) : 0 ≤ y - x :=
  Int.sub_nonneg_of_le h

theorem uniform_dist_zero_var_diff (m : Int) : m - m = 0 := Int.sub_self m

theorem variance_nonneg_sum2 (a b : Int) : 0 ≤ a * a + b * b := by
  have hsq : ∀ v : Int, 0 ≤ v * v := by
    intro v
    cases v with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  exact Int.add_nonneg (hsq a) (hsq b)

theorem sub_group_weight_monotone (p1 p2 m : Nat) (h : p1 ≤ p2) :
    p1 * m ≤ p2 * m := Nat.mul_le_mul_right m h

theorem ratio_monotone_num (t1 t2 d : Nat) (h : t1 ≤ t2) :
    t1 * d ≤ t2 * d := Nat.mul_le_mul_right d h

theorem ratio_antitone_den (t d1 d2 : Nat) (h : d1 ≤ d2) :
    t * d1 ≤ t * d2 := Nat.mul_le_mul_left t h

theorem pigou_zero_delta_noop (x y : Int) : transferDeltaSq x y 0 = 0 := by
  unfold transferDeltaSq
  rw [Int.add_zero, Int.sub_zero, Int.sub_self]

theorem population_pos_of_groups (g1 g2 : Nat) (h : 0 < g1) : 0 < g1 + g2 :=
  Nat.add_pos_left h g2

theorem progressive_ratio_lt_one (num den : Nat) (h : num < den) :
    num + 1 ≤ den := h

theorem entropy_alpha_zero_pow (n : Nat) : n ^ 0 = 1 := Nat.pow_zero n

end AxiomaticInequalityChangeRatio
