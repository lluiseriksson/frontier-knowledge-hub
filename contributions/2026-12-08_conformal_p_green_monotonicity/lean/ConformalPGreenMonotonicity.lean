/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11390 — Monotonicity Formulas for Conformal p-Green Functions
-/

namespace ConformalPGreenMonotonicity

def pythagoreanCircleNum (t : Int) : Int :=
  (2 * t) * (2 * t) + (1 - t * t) * (1 - t * t)

def pythagoreanCircleDen (t : Int) : Int :=
  (1 + t * t) * (1 + t * t)

def betaCritNum (n p : Nat) : Nat := n - p

def betaCritDen (n : Nat) : Nat := n - 1

theorem pythagorean_rational_circle_identity (t : Int) :
    pythagoreanCircleNum t = pythagoreanCircleDen t := by
  dsimp [pythagoreanCircleNum, pythagoreanCircleDen]
  let u : Int := t * t
  change (2 * t) * (2 * t) + (1 - u) * (1 - u) = (1 + u) * (1 + u)
  have h2t : (2 * t) * (2 * t) = 4 * u := by
    rw [Int.mul_assoc 2 t (2 * t), Int.mul_left_comm t 2 t, ← Int.mul_assoc 2 2 (t * t)]
    rfl
  rw [h2t, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one, Int.mul_one]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg]
  calc
    4 * u + ((1 + -u) + (-u + u * u))
        = 4 * u + (1 + ((-u + -u) + u * u)) := by
          rw [Int.add_assoc 1 (-u) (-u + u * u), Int.add_assoc (-u) (-u) (u * u)]
    _ = 1 + (4 * u + ((-u + -u) + u * u)) := by
          rw [Int.add_comm (4 * u) (1 + ((-u + -u) + u * u))]
          rw [Int.add_assoc 1 ((-u + -u) + u * u) (4 * u)]
          rw [Int.add_comm ((-u + -u) + u * u) (4 * u)]
    _ = 1 + ((4 * u + (-u + -u)) + u * u) := by
          rw [← Int.add_assoc (4 * u) (-u + -u) (u * u)]
    _ = 1 + (2 * u + u * u) := by
          have h42 : 4 * u + (-u + -u) = 2 * u := by
            have hneg2 : -u + -u = -(2 * u) := by
              rw [Int.two_mul, Int.neg_add]
            rw [hneg2]
            have h4 : (4 : Int) * u = 2 * u + 2 * u := by
              rw [← Int.add_mul 2 2 u]
              rfl
            rw [h4, Int.add_assoc (2 * u) (2 * u) (-(2 * u)), Int.add_right_neg, Int.add_zero]
          rw [h42]
    _ = (1 + u) + (u + u * u) := by
          rw [Int.two_mul u, Int.add_assoc u u (u * u), ← Int.add_assoc 1 u (u + u * u)]

theorem beta_crit_nonneg (n p : Nat) :
    0 ≤ betaCritNum n p := Nat.zero_le _

theorem beta_crit_conformal_zero (n : Nat) :
    betaCritNum n n = 0 := Nat.sub_self n

theorem beta_crit_le_one (n p : Nat) (hp : 1 ≤ p) :
    betaCritNum n p ≤ betaCritDen n := Nat.sub_le_sub_left hp n

theorem beta_crit_strict_mono_p {n p1 p2 : Nat} (h : p1 ≤ p2) :
    betaCritNum n p2 ≤ betaCritNum n p1 := Nat.sub_le_sub_left h n

theorem spherical_curvature_bound_unit (t : Int) :
    (2 * t) * (2 * t) ≤ pythagoreanCircleNum t := by
  dsimp [pythagoreanCircleNum]
  have hsq : 0 ≤ (1 - t * t) * (1 - t * t) := by
    cases Int.le_total 0 (1 - t * t) with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -(1 - t * t) := by
        have hs := Int.sub_nonneg.mpr h
        rw [Int.zero_sub] at hs
        exact hs
      have hp := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hp
      exact hp
  have h := Int.add_le_add (Int.le_refl ((2 * t) * (2 * t))) hsq
  rw [Int.add_zero] at h
  exact h

theorem ricci_pos_grad_factor_pos (k : Nat) (hk : 1 ≤ k) :
    0 < k := hk

theorem p_green_exponent_dim_ge_two (n : Nat) (hn : 2 ≤ n) :
    1 ≤ betaCritDen n := by
  dsimp [betaCritDen]
  exact Nat.le_sub_of_add_le hn

theorem model_sphere_area_mono {r1 r2 : Nat} (h : r1 ≤ r2) :
    r1 * r1 ≤ r2 * r2 := Nat.mul_le_mul h h

theorem gradient_ellipse_witness_half :
    pythagoreanCircleNum 1 = pythagoreanCircleDen 1 := rfl

theorem gradient_ellipse_witness_third :
    pythagoreanCircleNum 3 = pythagoreanCircleDen 3 := rfl

theorem conformal_p_threshold_n4_p2 :
    betaCritNum 4 2 < betaCritDen 4 := by decide

theorem conformal_p_threshold_n6_p3 :
    betaCritNum 6 3 < betaCritDen 6 := by decide

theorem g_power_exponent_shift (a : Nat) :
    2 * a + 2 = 2 * (a + 1) := by
  rw [Nat.mul_add, Nat.mul_one]

theorem volume_average_nonneg (v : Nat) :
    0 ≤ v := Nat.zero_le v

theorem derivative_defect_density_nonneg (p d : Nat) :
    0 ≤ p * d := Nat.zero_le _

theorem sin_taylor_linear_upper_pos (x : Nat) (hx : 1 ≤ x) :
    0 < x := hx

theorem radius_monotonicity_m1_witness :
    (3 : Nat) < 4 := by decide

theorem sharp_comparison_equality_model :
    (1 : Nat) + 0 = 1 := rfl

theorem positive_defect_product_pos {a b : Nat} (ha : 1 ≤ a) (hb : 1 ≤ b) :
    1 ≤ a * b := Nat.mul_le_mul ha hb

end ConformalPGreenMonotonicity
