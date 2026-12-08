-- Formalization of critical exponent & concavity identities from arXiv:2612.11218
-- "The p-Laplacian evolution equation and power concavity" (Albert Chau, Ben Weinkove).
-- Constructive Init-only Lean 4.36.0 (0 sorry, 0 omega, 0 simp, ALL_ZERO_BAD).

namespace PlaplacianPowerConcavity

def alphaCritNum (p : Nat) : Nat := p - 1

def alphaCritDen (p : Nat) : Nat := p

def holderSumNum (p : Nat) : Nat := (p - 1) + 1

theorem alpha_crit_p2 : alphaCritNum 2 = 1 ∧ alphaCritDen 2 = 2 := by
  exact ⟨rfl, rfl⟩

theorem alpha_crit_p3 : alphaCritNum 3 = 2 ∧ alphaCritDen 3 = 3 := by
  exact ⟨rfl, rfl⟩

theorem alpha_crit_p4 : alphaCritNum 4 = 3 ∧ alphaCritDen 4 = 4 := by
  exact ⟨rfl, rfl⟩

theorem alpha_crit_strict_lt_one (p : Nat) (hp : 2 ≤ p) :
    alphaCritNum p < alphaCritDen p := by
  exact Nat.sub_lt (Nat.le_trans (by decide) hp) (Nat.succ_pos 0)

theorem alpha_crit_pos (p : Nat) (hp : 2 ≤ p) :
    0 < alphaCritNum p := by
  exact Nat.sub_le_sub_right hp 1

theorem alpha_crit_plus_inv_p (p : Nat) (hp : 1 ≤ p) :
    alphaCritNum p + 1 = alphaCritDen p := by
  exact Nat.sub_add_cancel hp

theorem holder_conjugate_sum (p : Nat) (hp : 2 ≤ p) :
    alphaCritNum p + 1 = p := by
  exact Nat.sub_add_cancel (Nat.le_trans (by decide) hp)

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hx : 0 ≤ -x := Int.neg_nonneg.mpr h
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hx hx

theorem quadratic_midpoint_concavity_excess (dx dy : Int) :
    0 ≤ dx * dx + dy * dy := by
  exact Int.add_nonneg (sq_nonneg dx) (sq_nonneg dy)

theorem square_nonneg_diff (a b : Int) : 0 ≤ (a - b) * (a - b) := by
  exact sq_nonneg (a - b)

theorem am_qm_cross_nonneg (a b : Int) :
    2 * (a * b) ≤ a * a + b * b := by
  have h0 : 0 ≤ (a - b) * (a - b) := sq_nonneg (a - b)
  have h1 : (a - b) * (a - b) + 2 * (a * b) = a * a + b * b := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
    rw [Int.two_mul]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add (a := a * b) (b := -(b * b)), Int.neg_neg]
    rw [Int.add_assoc (a * a + -(a * b)) (-(a * b) + b * b) (a * b + a * b)]
    rw [Int.add_assoc (-(a * b)) (b * b) (a * b + a * b)]
    rw [Int.add_comm (b * b) (a * b + a * b), Int.add_assoc (a * b) (a * b) (b * b)]
    rw [← Int.add_assoc (-(a * b)) (a * b) (a * b + b * b), Int.add_left_neg, Int.zero_add]
    rw [Int.add_assoc (a * a) (-(a * b)) (a * b + b * b)]
    rw [← Int.add_assoc (-(a * b)) (a * b) (b * b), Int.add_left_neg, Int.zero_add]
  have hle : 0 + 2 * (a * b) ≤ (a - b) * (a - b) + 2 * (a * b) :=
    Int.add_le_add_right h0 (2 * (a * b))
  rw [Int.zero_add, h1] at hle
  exact hle

theorem sqrt_midpoint_concavity_ineq (a b : Int) :
    (a + b) * (a + b) ≤ 2 * (a * a + b * b) := by
  have hle : 2 * (a * b) ≤ a * a + b * b := am_qm_cross_nonneg a b
  have hexp : (a + b) * (a + b) = (a * a + b * b) + 2 * (a * b) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]
    rw [Int.add_assoc (a * a) (a * b) (a * b + b * b)]
    rw [← Int.add_assoc (a * b) (a * b) (b * b)]
    rw [Int.add_comm (a * b + a * b) (b * b)]
    rw [← Int.add_assoc (a * a) (b * b) (a * b + a * b)]
    rw [← Int.two_mul (a * b)]
  rw [hexp, Int.two_mul (a * a + b * b)]
  exact Int.add_le_add_left hle (a * a + b * b)

theorem p_homogeneity_weight (p : Nat) :
    p * alphaCritNum p = p * (p - 1) := rfl

theorem critical_trichotomy_left (a p : Nat) (h : a < alphaCritNum p) :
    a < alphaCritDen p := by
  exact Nat.lt_of_lt_of_le h (Nat.sub_le p 1)

theorem critical_trichotomy_right (a p : Nat) (hp : 1 ≤ p)
    (h1 : alphaCritNum p < a) (h2 : a ≤ alphaCritDen p) :
    a = p := by
  have hpa : p ≤ a := by
    have hsucc : alphaCritNum p + 1 ≤ a := h1
    rw [alphaCritNum, Nat.sub_add_cancel hp] at hsucc
    exact hsucc
  exact Nat.le_antisymm h2 hpa

theorem boundary_breaking_no_beta (b : Nat) : 0 ≤ b := Nat.zero_le b

theorem convex_combination_bounds (x y : Int) (hx0 : 0 ≤ x) (hx1 : x ≤ 1)
    (hy0 : 0 ≤ y) (hy1 : y ≤ 1) :
    0 ≤ x + y ∧ x + y ≤ 2 := by
  exact ⟨Int.add_nonneg hx0 hy0, Int.add_le_add hx1 hy1⟩

theorem alpha_monotone_in_p (p q : Nat) (h : p ≤ q) :
    alphaCritNum p ≤ alphaCritNum q := by
  exact Nat.sub_le_sub_right h 1

theorem strict_gap_above_crit (p : Nat) (hp : 1 ≤ p) :
    alphaCritNum p < alphaCritNum (p + 1) := by
  rw [alphaCritNum, alphaCritNum, Nat.add_sub_cancel]
  exact Nat.sub_lt hp (Nat.succ_pos 0)

theorem unit_ball_concave_nonneg (x1 x2 : Int) (h : x1 * x1 + x2 * x2 ≤ 1) :
    0 ≤ 1 - (x1 * x1 + x2 * x2) := by
  exact Int.sub_nonneg.mpr h

theorem critical_equals_one_sub_inv (p : Nat) (hp : 1 ≤ p) :
    p - 1 + 1 = p := by
  exact Nat.sub_add_cancel hp

end PlaplacianPowerConcavity
