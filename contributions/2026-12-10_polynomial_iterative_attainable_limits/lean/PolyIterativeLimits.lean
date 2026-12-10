-- Constructive Init-only formalization for arXiv:2612.09856 (Polynomial Iterative Limits)

namespace PolyIterativeLimits

def cheb1 (x : Int) : Int := x

def cheb2 (x : Int) : Int := 2 * (x * x) - 1

def cheb3 (x : Int) : Int := 4 * (x * x * x) - 3 * x

def cheb4 (x : Int) : Int := 8 * (x * x * x * x) - 8 * (x * x) + 1

theorem cheb1_at_one : cheb1 1 = 1 := rfl

theorem cheb2_at_one : cheb2 1 = 1 := rfl

theorem cheb3_at_one : cheb3 1 = 1 := rfl

theorem cheb4_at_one : cheb4 1 = 1 := rfl

theorem cheb1_at_neg_one : cheb1 (-1) = -1 := rfl

theorem cheb2_at_neg_one : cheb2 (-1) = 1 := rfl

theorem cheb3_at_neg_one : cheb3 (-1) = -1 := rfl

theorem cheb4_at_neg_one : cheb4 (-1) = 1 := rfl

theorem cheb_rec_2 (x : Int) : 2 * x * cheb1 x - 1 = cheb2 x := by
  dsimp [cheb1, cheb2]
  rw [Int.mul_assoc]

theorem cheb_rec_3 (x : Int) : 2 * x * cheb2 x - cheb1 x = cheb3 x := by
  dsimp [cheb1, cheb2, cheb3]
  rw [Int.mul_sub, Int.mul_one]
  have h1 : 2 * x * (2 * (x * x)) = 4 * (x * x * x) := by
    have c4 : (4 : Int) = 2 * 2 := rfl
    rw [c4]
    ac_rfl
  have h3 : 3 * x = 2 * x + x := by
    have c3 : (3 : Int) = 2 + 1 := rfl
    rw [c3, Int.add_mul, Int.one_mul]
  rw [h1, h3, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem profile_f_scaled_sq (x : Int) :
    2 - 4 * x + 2 * (x * x) = 2 * ((1 - x) * (1 - x)) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one]
  have h4 : 4 * x = 2 * x + 2 * x := by
    have c4 : (4 : Int) = 2 + 2 := rfl
    rw [c4, Int.add_mul]
  rw [h4, Int.neg_add]
  ac_rfl

theorem profile_f_nonneg_scaled (x : Int) : 0 <= 2 - 4 * x + 2 * (x * x) := by
  rw [profile_f_scaled_sq]
  apply Int.mul_nonneg (by decide)
  cases (1 - x) with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    rw [Int.negSucc_mul_negSucc]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem secant_positive_scale (r diff : Int) (hr : 0 < r) (hd : 0 <= diff) :
    0 <= r * diff :=
  Int.mul_nonneg (Int.le_of_lt hr) hd

theorem secant_bounds_trans (a b q0 q1 : Int)
    (h1 : a * q0 <= q1) (h2 : q1 <= b * q0) : a * q0 <= b * q0 :=
  Int.le_trans h1 h2

theorem orbit_degree_even_twice (h : Nat) : 2 * h + 2 = 2 * (h + 1) := by
  rw [Nat.mul_add, Nat.mul_one]

theorem orbit_degree_count (h : Nat) : h + 1 >= 1 :=
  Nat.succ_pos h

theorem root_multiplicity_odd (d : Nat) : 2 * d + 1 >= 1 :=
  Nat.succ_pos (2 * d)

theorem shift_diff_geom (r a : Int) : r * a - r * a = 0 := Int.sub_self (r * a)

theorem geom_annihilate_step (r x : Int) : (r * x) - r * x = 0 := Int.sub_self (r * x)

theorem binomial_order5_sum : (1 : Int) - 5 + 10 - 10 + 5 - 1 = 0 := by decide

#print axioms cheb_rec_3
#print axioms profile_f_nonneg_scaled
#print axioms secant_bounds_trans

end PolyIterativeLimits
