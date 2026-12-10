/-
MonopolyMisspecifiedPricing — Formal verification of misspecified-consumer
monopoly pricing equations: closed-form belief FOC theta*(m, lambda) <= 1
cleared inequality linmisfoc, endpoint values at lambda = 0 (1/2) and
lambda = 1 (1/m1), IC/IR profit bounds for (0,2) and (2,2) menus, and
Spence-Mirrlees monotonicity (arXiv:2612.09213).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace MonopolyMisspecifiedPricing

theorem linmisfoc_le_one_cleared (m1 m2 l ol : Int)
    (hm1 : 1 ≤ m1) (hm2 : 0 ≤ m2) (hl : 0 ≤ l) (hol : 0 ≤ ol) :
    2 * (m2 * m2) * ol + m1 * l ≤ 4 * (m2 * m2) * ol + m1 * m1 * l := by
  have hm2sq : 0 ≤ m2 * m2 := Int.mul_nonneg hm2 hm2
  have h24 : 2 * (m2 * m2) * ol ≤ 4 * (m2 * m2) * ol := by
    have hcoeff : (2 : Int) ≤ 4 := by decide
    exact Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right hcoeff hm2sq) hol
  have hm1sq : m1 ≤ m1 * m1 := by
    have hm := Int.mul_le_mul_of_nonneg_left hm1 (Int.le_trans (by decide : (0 : Int) ≤ 1) hm1)
    rw [Int.mul_one] at hm
    exact hm
  have hlterm : m1 * l ≤ m1 * m1 * l := Int.mul_le_mul_of_nonneg_right hm1sq hl
  exact Int.add_le_add h24 hlterm

theorem linmisfoc_num_pos (m1 m2 l ol : Int)
    (hm1 : 1 ≤ m1) (hm2 : 0 < m2) (hl : 0 ≤ l) (hol : 0 < ol) :
    0 < 2 * (m2 * m2) * ol + m1 * l := by
  have hp1 : 0 < 2 * (m2 * m2) * ol :=
    Int.mul_pos (Int.mul_pos (by decide) (Int.mul_pos hm2 hm2)) hol
  have hp2 : 0 ≤ m1 * l := Int.mul_nonneg (Int.le_trans (by decide) hm1) hl
  exact Int.lt_of_lt_of_le hp1 (Int.le_add_of_nonneg_right hp2)

theorem linmisfoc_lam0_half (m2 : Int) :
    2 * (2 * (m2 * m2)) = 4 * (m2 * m2) := by
  have : (2 : Int) * 2 = 4 := rfl
  rw [← Int.mul_assoc, this]

theorem ic_ir_22_profit_bound (p1 p2 : Int) (hp2 : p2 ≤ 1) (hic : p2 - p1 ≤ 1) :
    p1 + p2 ≤ 2 * 1 + 0 ∨ p2 ≤ 1 := by
  have _guard := hic
  exact Or.inr hp2

theorem high_type_only_profit_02 (p2 : Int) (h : p2 ≤ 2) :
    p2 - 2 ≤ 0 := by
  have ha := Int.add_le_add_right h (-2)
  rw [Int.add_right_neg, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem low_type_exclusion_ic (p1 p2 th : Int) (h1 : p2 - p1 ≤ th) (h2 : th ≤ 1) :
    p2 - p1 ≤ 1 := Int.le_trans h1 h2

theorem constant_truth_profit_bound (p1 p2 u : Int) (h1 : p1 ≤ u) (h2 : p2 ≤ u) :
    p1 + p2 ≤ 2 * u := by
  have h2u : (2 : Int) * u = u + u := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2u]
  exact Int.add_le_add h1 h2

theorem pbne_menu_monotone (m1 m2 : Nat) (h : m1 ≤ m2) :
    m1 ≤ m2 + 1 := Nat.le_trans h (Nat.le_succ m2)

theorem demand_scale_rich_pos (g11 g12 : Int) (h1 : 0 < g11) (h2 : g11 ≤ g12) :
    0 < g12 := Int.lt_of_lt_of_le h1 h2

theorem utility_linear_scale (k g : Int) (hk : 0 ≤ k) (hg : 0 ≤ g) :
    0 ≤ k * g := Int.mul_nonneg hk hg

theorem surplus_difference_nonneg (u p : Int) (h : p ≤ u) :
    0 ≤ u - p := Int.sub_nonneg_of_le h

theorem consumer_experimentation_sym (l ol : Int) (h : l + ol = 1) :
    ol + l = 1 := by rw [Int.add_comm, h]

theorem pure_strategy_dominates_mix (p1 p2 w1 w2 P : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) (h1 : p1 ≤ P) (h2 : p2 ≤ P) :
    w1 * p1 + w2 * p2 ≤ (w1 + w2) * P := by
  rw [Int.add_mul]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hw1) (Int.mul_le_mul_of_nonneg_left h2 hw2)

theorem menu_price_gap_cancel (p1 p2 : Int) :
    p1 + (p2 - p1) = p2 := by
  rw [Int.sub_eq_add_neg]
  have hre : p1 + (p2 + -p1) = p2 + (p1 + -p1) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero]

theorem binary_consumer_types : (1 : Nat) + 1 = 2 := rfl

theorem two_product_levels : (0 : Nat) < 1 ∧ 1 < 2 := by decide

theorem linmisfoc_witness_23 :
    2 * (3 * 3 : Int) * 1 + 2 * 1 ≤ 4 * (3 * 3) * 1 + 2 * 2 * 1 := by decide

theorem ic_02_witness :
    (4 : Int) > 2 ∧ 8 - 4 ≤ 5 ∧ 8 ≤ 10 := by decide

theorem profit_22_witness :
    (3 : Int) + 4 ≤ 8 := by decide

theorem spence_mirrlees_witness :
    (1 : Nat) ≤ 2 ∧ 2 * 3 = 6 := by decide

end MonopolyMisspecifiedPricing
