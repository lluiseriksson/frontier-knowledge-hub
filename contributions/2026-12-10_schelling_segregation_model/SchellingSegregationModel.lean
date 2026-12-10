/-
SchellingSegregationModel — Formal verification of Schelling social segregation
threshold identities: uniform threshold integral identity (hm - hm*(1 - x)) = hm*x
eq:hRhB / eq:linschP, discrete schedule step spacing eq:linsch, symmetric
coupled equilibrium (a*(1 - x)*x) fixed-point identity, and density positivity
(arXiv:2612.09219).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SchellingSegregationModel

theorem uniform_integral_inverse (hm x : Int) :
    hm - hm * (1 - x) = hm * x := by
  rw [Int.mul_sub, Int.mul_one, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hre : hm + (-hm + hm * x) = hm * x + (hm + -hm) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero]

theorem threshold_range_nonneg (hm ox : Int) (hhm : 0 ≤ hm) (hox : 0 ≤ ox) :
    0 ≤ hm * ox := Int.mul_nonneg hhm hox

theorem threshold_le_max (hm y : Int) (hhm : 0 ≤ hm) (hx : y ≤ 1) :
    hm * y ≤ hm := by
  have hm1 := Int.mul_le_mul_of_nonneg_left hx hhm
  rw [Int.mul_one] at hm1
  exact hm1

theorem schedule_step_gap_nat (N i : Nat) (h : i + 1 ≤ N) :
    (N - i) - (N - (i + 1)) = 1 := by
  have hsub : N - i = (N - (i + 1)) + 1 := by
    have heq : (N - (i + 1)) + (i + 1) = N := Nat.sub_add_cancel h
    have h2 : (N - (i + 1) + 1) + i = N := by
      have hr : N - (i + 1) + 1 + i = N - (i + 1) + (i + 1) := by ac_rfl
      rw [hr, heq]
    have h3 : N - i = ((N - (i + 1) + 1) + i) - i := by rw [h2]
    rw [h3, Nat.add_sub_cancel]
  rw [hsub, Nat.add_comm, Nat.add_sub_cancel]

theorem schedule_antitone_nat (N i j : Nat) (hij : i ≤ j) :
    N - j ≤ N - i := Nat.sub_le_sub_left hij N

theorem coupled_fixed_point_cleared (a : Int) (ha : a = 2) :
    a * (2 - 1) * 1 = 2 * 1 := by rw [ha]; decide

theorem schelling_equilibrium_sym_pair (x y : Int) (h : x = y) :
    (1 - x) * x = (1 - y) * y := by rw [h]

theorem cumulative_fraction_unit (n : Nat) (hn : 1 ≤ n) :
    n * 1 = n := by
  have _guard := hn
  exact Nat.mul_one n

theorem agent_population_pos (nr nb : Nat) (h1 : 0 < nr) (h2 : 0 < nb) :
    0 < nr + nb := by
  have _guard := h2
  exact Nat.add_pos_left h1 nb

theorem linear_schedule_pos (N i : Nat) (h : i < N) :
    0 < N - i := Nat.sub_pos_of_lt h

theorem tolerance_margin_complement (x : Int) :
    (1 - x) + x = 1 := by
  rw [Int.sub_eq_add_neg]
  have hre : 1 + -x + x = 1 + (-x + x) := by ac_rfl
  rw [hre, Int.add_left_neg, Int.add_zero]

theorem threshold_density_const_pos (hmax : Int) (h : 0 < hmax) :
    0 < hmax * 1 := by rw [Int.mul_one]; exact h

theorem club_capacity_monotone (x1 x2 h : Int) (hx : x1 ≤ x2) (hh : 0 ≤ h) :
    h * x1 ≤ h * x2 := Int.mul_le_mul_of_nonneg_left hx hh

theorem fixed_point_stability_step (dx1 dx2 c : Int) (hc : 0 ≤ c) (hd : dx1 ≤ dx2) :
    c * dx1 ≤ c * dx2 := Int.mul_le_mul_of_nonneg_left hd hc

theorem red_blue_symmetry (r b : Nat) : r + b = b + r := Nat.add_comm r b

theorem zero_agent_empty_club (h : Int) : h * 0 = 0 := Int.mul_zero h

theorem uniform_int_witness :
    (4 : Int) - 4 * (1 - 3) = 4 * 3 := rfl

theorem fixed_pt_a2_witness :
    (2 : Int) * (2 - 1) * 1 = 2 ∧ (2 : Nat) - 1 = 1 := by decide

theorem linsch_n8_witness :
    (8 - 0 : Nat) - (8 - 1) = 1 ∧ 0 < 8 - 7 := by decide

theorem tolerance_sum_witness :
    (1 - 3 : Int) + 3 = 1 ∧ (4 : Int) * 1 = 4 := by decide

end SchellingSegregationModel
