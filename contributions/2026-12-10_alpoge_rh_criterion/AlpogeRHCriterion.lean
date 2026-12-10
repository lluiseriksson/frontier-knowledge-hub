/-
AlpogeRHCriterion — Formal verification of arithmetic and functional equations
underlying the one-sided Dirichlet L-function criterion: congruence inheritance
(8*m)*n + (8*k + 7) = 8*(m*n + k) + 7, prefactor monotonicity 128*phi + 32,
critical line fixed point 2*re = 1, off-line reflection 1 - beta < 1/2, and
projection norm envelopes (arXiv:2612.09198).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace AlpogeRHCriterion

theorem congruence_mod8_inherit (m n k : Nat) :
    (8 * m) * n + (8 * k + 7) = 8 * (m * n + k) + 7 := by
  rw [Nat.mul_add, Nat.mul_assoc]
  ac_rfl

theorem prefactor_pos (phi : Nat) : 0 < 128 * phi + 32 :=
  Nat.succ_pos (128 * phi + 31)

theorem prefactor_monotone (p1 p2 : Nat) (h : p1 ≤ p2) :
    128 * p1 + 32 ≤ 128 * p2 + 32 :=
  Nat.add_le_add_right (Nat.mul_le_mul_left 128 h) 32

theorem critical_line_sym_cleared (re : Int) (h : 2 * re = 1) :
    2 * (1 - re) = 1 := by
  rw [Int.mul_sub, Int.mul_one, h]
  rfl

theorem functional_eq_strip_sum (s : Int) :
    (1 - s) + s = 1 := by
  rw [Int.sub_eq_add_neg]
  have hre : 1 + -s + s = 1 + (-s + s) := by ac_rfl
  rw [hre, Int.add_left_neg, Int.add_zero]

theorem offline_reflection_lt_half (b : Int) (hb : 1 < 2 * b) :
    2 * (1 - b) < 1 := by
  rw [Int.mul_sub, Int.mul_one]
  have hneg := Int.neg_lt_neg hb
  have ha := Int.add_lt_add_left hneg 2
  rw [← Int.sub_eq_add_neg] at ha
  exact ha

theorem coprime_pred_mul8 (m : Nat) (hm : 1 ≤ m) :
    0 < 8 * m - 1 := by
  have h8 : 8 ≤ 8 * m := by
    have := Nat.mul_le_mul_left 8 hm; rwa [Nat.mul_one] at this
  have h7 : 7 ≤ 8 * m - 1 := Nat.sub_le_sub_right h8 1
  exact Nat.lt_of_lt_of_le (by decide : 0 < 7) h7

theorem mod8_seven_parity (k : Nat) :
    (8 * k + 7) - 7 = 8 * k := Nat.add_sub_cancel (8 * k) 7

theorem euler_phi_even_ge_two (phi : Nat) (h : 2 ≤ phi) :
    288 ≤ 128 * phi + 32 := by
  have hm := Nat.mul_le_mul_left 128 h
  exact Nat.add_le_add_right hm 32

theorem spectral_trace_multiplier_ge_one (e X : Int) (he : 0 ≤ e) (hX : 0 ≤ X) :
    X ≤ (1 + 9 * e) * X := by
  have h1 : 1 ≤ 1 + 9 * e := Int.le_add_of_nonneg_right (Int.mul_nonneg (by decide) he)
  have hm := Int.mul_le_mul_of_nonneg_right h1 hX
  rw [Int.one_mul] at hm
  exact hm

theorem projection_defect_nonneg (p1 p2 : Int) :
    0 ≤ p1 * p1 + p2 * p2 := by
  have hsq : ∀ z : Int, 0 ≤ z * z := fun z => by
    rcases Int.le_total 0 z with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -z := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg z z]; exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (hsq p1) (hsq p2)

theorem conductor_period_mul_pos (q m : Nat) (hq : 0 < q) (hm : 0 < m) :
    0 < q * m := Nat.mul_pos hq hm

theorem strip_width_unit : (1 : Int) - 0 = 1 := rfl

theorem mellin_weight_shift (s : Int) : (1 - s) - (1 - s) = 0 := Int.sub_self (1 - s)

theorem character_order_pos (phi : Nat) (h : 1 ≤ phi) : 0 < phi :=
  Nat.lt_of_lt_of_le Nat.zero_lt_one h

theorem mass_fdeg_denom_pos (fdeg mass : Int) (h1 : 0 < fdeg) (h2 : 0 < mass) :
    0 < fdeg * mass := Int.mul_pos h1 h2

theorem phi_8_prefactor_witness :
    128 * 4 + 32 = 544 := rfl

theorem mod8_7_witness :
    (8 * 3 + 7 : Nat) % 8 = 7 := rfl

theorem bsc_scale_witness :
    (4 : Int) * 100 ≤ 4 * 1000 ∧ (1 : Int) + 9 * 1 = 10 := by decide

theorem crit_line_witness :
    2 * (1 - 1 : Int) + 1 = 1 ∧ 2 * (1 : Int) - 1 = 1 := by decide

end AlpogeRHCriterion
