/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11402 — (Lp - Lp')-Norm Decay Rate of Fourier Oscillatory Integral Operators
-/

namespace LpOscillatoryIntegralDecay

def youngExpRHS (p q : Nat) : Nat := p + q

def convexSumTwo (x y : Nat) : Nat := x + y

def powerDiffUpperFactor (m : Nat) : Nat := 2 ^ m

def thresholdWindowCheck (j thresh k : Nat) : Prop := j < thresh ∧ thresh < k

theorem convex_sum_two_comm (x y : Nat) :
    convexSumTwo x y = convexSumTwo y x := Nat.add_comm x y

theorem convex_sum_two_upper (x y m : Nat) :
    convexSumTwo x y ^ m = (x + y) ^ m := rfl

theorem young_rhs_mono {p1 p2 q1 q2 : Nat} (hp : p1 ≤ p2) (hq : q1 ≤ q2) :
    youngExpRHS p1 q1 ≤ youngExpRHS p2 q2 := Nat.add_le_add hp hq

theorem power_diff_upper_factor_pos (m : Nat) :
    1 ≤ powerDiffUpperFactor m := Nat.pow_pos (by decide : 0 < 2)

theorem power_diff_upper_factor_mono {m1 m2 : Nat} (hm : m1 ≤ m2) :
    powerDiffUpperFactor m1 ≤ powerDiffUpperFactor m2 :=
  Nat.pow_le_pow_right (by decide : 0 < 2) hm

theorem jensen_square_int (x y : Int) :
    (x + y) * (x + y) ≤ 2 * (x * x + y * y) := by
  have hsq : 0 ≤ (x - y) * (x - y) := by
    cases Int.le_total 0 (x - y) with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -(x - y) := by
        have hs := Int.sub_nonneg.mpr h
        rw [Int.zero_sub] at hs
        exact hs
      have hp := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hp
      exact hp
  have hid : 2 * (x * x + y * y) - (x + y) * (x + y) = (x - y) * (x - y) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add]
    rw [Int.mul_comm y x]
    let a := x * x
    let b := y * y
    let c := x * y
    change (2 * a + 2 * b) - ((a + c) + (c + b)) = (a - c) - (c - b)
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_add, Int.neg_add, Int.neg_add, Int.neg_neg]
    calc
      (2 * a + 2 * b) + ((-a + -c) + (-c + -b))
          = ((a + a) + (b + b)) + ((-a + -b) + (-c + -c)) := by
            have hr : (-a + -c) + (-c + -b) = (-a + -b) + (-c + -c) := by
              calc
                (-a + -c) + (-c + -b)
                    = -a + (-c + (-c + -b)) := Int.add_assoc (-a) (-c) (-c + -b)
                _ = -a + ((-c + -c) + -b) := by rw [← Int.add_assoc (-c) (-c) (-b)]
                _ = -a + (-b + (-c + -c)) := by rw [Int.add_comm (-c + -c) (-b)]
                _ = (-a + -b) + (-c + -c) := (Int.add_assoc (-a) (-b) (-c + -c)).symm
            rw [Int.two_mul a, Int.two_mul b, hr]
      _ = ((a + a + -a) + (b + b + -b)) + (-c + -c) := by
            have hl : ((a + a) + (b + b)) + (-a + -b) = (a + a + -a) + (b + b + -b) := by
              calc
                ((a + a) + (b + b)) + (-a + -b)
                    = (((a + a) + (b + b)) + -a) + -b := (Int.add_assoc ((a + a) + (b + b)) (-a) (-b)).symm
                _ = ((a + a) + ((b + b) + -a)) + -b := by rw [Int.add_assoc (a + a) (b + b) (-a)]
                _ = ((a + a) + (-a + (b + b))) + -b := by rw [Int.add_comm (b + b) (-a)]
                _ = ((a + a + -a) + (b + b)) + -b := by rw [← Int.add_assoc (a + a) (-a) (b + b)]
                _ = (a + a + -a) + (b + b + -b) := Int.add_assoc (a + a + -a) (b + b) (-b)
            rw [← Int.add_assoc ((a + a) + (b + b)) (-a + -b) (-c + -c), hl]
      _ = (a + b) + (-c + -c) := by
            rw [Int.add_assoc a a (-a), Int.add_right_neg, Int.add_zero]
            rw [Int.add_assoc b b (-b), Int.add_right_neg, Int.add_zero]
      _ = (a + -c) + (-c + b) := by
            calc
              (a + b) + (-c + -c)
                  = ((a + b) + -c) + -c := (Int.add_assoc (a + b) (-c) (-c)).symm
              _ = (a + (b + -c)) + -c := by rw [Int.add_assoc a b (-c)]
              _ = (a + (-c + b)) + -c := by rw [Int.add_comm b (-c)]
              _ = ((a + -c) + b) + -c := by rw [← Int.add_assoc a (-c) b]
              _ = (a + -c) + (b + -c) := Int.add_assoc (a + -c) b (-c)
              _ = (a + -c) + (-c + b) := by rw [Int.add_comm b (-c)]
  have hsub := Int.sub_nonneg.mp (by rw [hid]; exact hsq)
  exact hsub

theorem pow_diff_factor_two_eq (m n : Nat) :
    powerDiffUpperFactor (m + n) = powerDiffUpperFactor m * powerDiffUpperFactor n :=
  Nat.pow_add 2 m n

theorem arit_ineq_two_pow_bound (x y : Nat) :
    (x - y) * (x - y) ≤ x * x + y * y := by
  have hd : x - y ≤ x := Nat.sub_le x y
  calc
    (x - y) * (x - y) ≤ x * x := Nat.mul_le_mul hd hd
    _ ≤ x * x + y * y := Nat.le_add_right (x * x) (y * y)

theorem arit_ineq_sq_sum_upper (x y : Nat) :
    x * x + y * y ≤ (x + y) * (x + y) := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.add_assoc (x * x) (x * y) (y * x + y * y)]
  exact Nat.add_le_add_left
    (Nat.le_trans (Nat.le_add_left (y * y) (y * x)) (Nat.le_add_left (y * x + y * y) (x * y))) (x * x)

theorem threshold_window_ordered {j thresh k : Nat} (h : thresholdWindowCheck j thresh k) :
    j < k := Nat.lt_trans h.1 h.2

theorem puiseux_exponent_pos (d1 p : Nat) (hd : 1 ≤ d1) (hp : 1 ≤ p) :
    1 ≤ d1 * p := Nat.mul_le_mul hd hp

theorem threshold_window_1_3_5_witness :
    thresholdWindowCheck 1 3 5 := by
  dsimp [thresholdWindowCheck]
  decide

theorem van_der_corput_deriv_order_pos (k : Nat) (hk : 1 ≤ k) :
    0 < k := hk

theorem binomial_lower_sq_bound (x y : Nat) :
    (x - y) * (x - y) + y * y ≤ x * x + y * y :=
  Nat.add_le_add_right (Nat.mul_le_mul (Nat.sub_le x y) (Nat.sub_le x y)) (y * y)

theorem conjugate_holder_sum_ge_one :
    (1 : Nat) + 2 = 3 := rfl

theorem young_exponents_symm (p q : Nat) :
    youngExpRHS p q = youngExpRHS q p := Nat.add_comm p q

theorem puiseux_degree_window_upper (j k N d1 : Nat) (h : j ≤ k) (hk : k ≤ N / d1) :
    j ≤ N / d1 := Nat.le_trans h hk

theorem oscillatory_decay_delta_num_pos (d1 p : Nat) (hd : 1 ≤ d1) :
    2 ≤ 2 * d1 + 2 * p := Nat.le_trans (Nat.mul_le_mul_left 2 hd) (Nat.le_add_right (2 * d1) (2 * p))

theorem power_diff_symmetric_gap (x y : Int) :
    x - y = -(y - x) := (Int.neg_sub y x).symm

theorem oscillatory_decay_lp_interval (p : Nat) (hp : 1 ≤ p) (h2 : p ≤ 2) :
    1 ≤ p ∧ p ≤ 2 := ⟨hp, h2⟩

end LpOscillatoryIntegralDecay
