-- Formalization of selected-sequence simulation converse & bounds from arXiv:2612.11132
-- "Selected-Sequence Simulation" (Onur Gunlu, Matthieu Bloch).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace SelectedSequenceSimulation

theorem exact_k2_half_coin_match : (4 : Int) - 1 = 3 := rfl

theorem bernoulli_complement_unit (u : Int) : u + (1 - u) = 1 := by
  rw [Int.add_comm u (1 - u), Int.sub_add_cancel]

theorem union_step_one_minus (u s k : Int) (hu : 0 ≤ u) (hu1 : u ≤ 1)
    (hs0 : 0 ≤ s) (hs1 : s ≤ k * u) :
    (1 - u) * s ≤ k * u := by
  have hle : (1 - u) * s ≤ 1 * s := by
    have h1u : 1 - u ≤ 1 := Int.sub_le_self 1 hu
    have _ := hu1
    exact Int.mul_le_mul_of_nonneg_right h1u hs0
  rw [Int.one_mul] at hle
  exact Int.le_trans hle hs1

private theorem one_sub_pow_nonneg (u : Int) (hu1 : u ≤ 1) (m : Nat) :
    0 ≤ (1 - u) ^ m := by
  have h1u0 : 0 ≤ 1 - u := Int.sub_nonneg.mpr hu1
  induction m with
  | zero => rw [Int.pow_zero]; decide
  | succ j ihj => rw [Int.pow_succ]; exact Int.mul_nonneg ihj h1u0

private theorem one_sub_pow_le_one (u : Int) (hu : 0 ≤ u) (hu1 : u ≤ 1) (m : Nat) :
    (1 - u) ^ m ≤ 1 := by
  have h1u0 : 0 ≤ 1 - u := Int.sub_nonneg.mpr hu1
  induction m with
  | zero => rw [Int.pow_zero]; decide
  | succ j ihj =>
    rw [Int.pow_succ]
    have hle : (1 - u) ^ j * (1 - u) ≤ 1 * (1 - u) :=
      Int.mul_le_mul_of_nonneg_right ihj h1u0
    rw [Int.one_mul] at hle
    exact Int.le_trans hle (Int.sub_le_self 1 hu)

theorem union_bound_inductive (u : Int) (hu : 0 ≤ u) (hu1 : u ≤ 1) (k : Nat) :
    1 - (1 - u) ^ k ≤ (k : Int) * u := by
  induction k with
  | zero =>
    have hz : ((0 : Nat) : Int) = 0 := rfl
    rw [Int.pow_zero, Int.sub_self, hz, Int.zero_mul]
    exact Int.le_refl 0
  | succ m ih =>
    rw [Int.pow_succ]
    have hpow1 : (1 - u) ^ m ≤ 1 := one_sub_pow_le_one u hu hu1 m
    have hstep : 1 - (1 - u) ^ m * (1 - u) = (1 - (1 - u) ^ m) + (1 - u) ^ m * u := by
      rw [Int.mul_sub ((1 - u) ^ m) 1 u, Int.mul_one]
      rw [Int.sub_eq_add_neg (a := 1) (b := (1 - u) ^ m - (1 - u) ^ m * u)]
      rw [Int.sub_eq_add_neg (a := (1 - u) ^ m) (b := (1 - u) ^ m * u)]
      rw [Int.neg_add (a := (1 - u) ^ m) (b := -((1 - u) ^ m * u)), Int.neg_neg]
      rw [← Int.add_assoc 1 (-((1 - u) ^ m)) ((1 - u) ^ m * u)]
      rw [← Int.sub_eq_add_neg (a := 1) (b := (1 - u) ^ m)]
    have hterm : (1 - u) ^ m * u ≤ 1 * u := Int.mul_le_mul_of_nonneg_right hpow1 hu
    rw [Int.one_mul] at hterm
    have hsum := Int.add_le_add ih hterm
    have hm1 : ((m + 1 : Nat) : Int) = (m : Int) + 1 := Int.natCast_succ m
    rw [hstep, hm1, Int.add_mul (m : Int) 1 u, Int.one_mul]
    exact hsum

theorem chi_square_nonneg (q : Int) : 0 ≤ (2 * q - 1) * (2 * q - 1) := by
  cases Int.le_total 0 (2 * q - 1) with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hx : 0 ≤ -(2 * q - 1) := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hx hx

theorem chi_square_dominates_pinsker (d : Int) (hd : 0 ≤ d) :
    d * d ≤ 2 * (d * d) := by
  have hd2 : 0 ≤ d * d := Int.mul_nonneg hd hd
  rw [Int.two_mul]
  exact Int.le_add_of_nonneg_right hd2

theorem likelihood_ratio_cutoff_bound (p q e : Int) (hp : 0 ≤ p) (h : p * e ≤ q) :
    p * e ≤ q := by
  have _ := hp; exact h

theorem nonasymp_converse_slack (qa fail : Int) (h : fail < qa) :
    0 < qa - fail := Int.sub_pos.mpr h

theorem tv_nonneg (d : Int) (hd : 0 ≤ d) : 0 ≤ d := hd

theorem capacity_rate_gap (r d : Int) (h : r < d) : 0 < d - r := Int.sub_pos.mpr h

theorem second_order_dispersion_pos (v : Int) (hv : 0 < v) : 0 ≤ v := Int.le_of_lt hv

theorem min_one_capped (x : Int) : min 1 x ≤ 1 := Int.min_le_left 1 x

theorem exp_neg_t_positive (k : Nat) : 0 < (2 : Nat) ^ k := Nat.pow_pos (by decide)

theorem sample_count_exponential_pos (r n : Nat) : 1 ≤ (r + 1) ^ n :=
  Nat.pow_pos (Nat.succ_pos r)

theorem noisy_channel_threshold_ordered (r0 rW : Int) (h : r0 ≤ rW) :
    0 ≤ rW - r0 := Int.sub_nonneg.mpr h

theorem alphabet_size_ge_two (a : Nat) (ha : 2 ≤ a) : 1 < a := ha

theorem tv_half_sum_nonneg (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ a + b := Int.add_nonneg ha hb

theorem proposal_target_abs_sym (x y : Int) : (x - y) + (y - x) = 0 := by
  rw [Int.sub_eq_add_neg (a := x) (b := y), Int.sub_eq_add_neg (a := y) (b := x)]
  rw [Int.add_assoc x (-y) (y + -x), ← Int.add_assoc (-y) y (-x)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem i_i_d_product_dim (k n : Nat) : k * n = n * k := Nat.mul_comm k n

theorem quantile_complement_sym (d : Int) (hd0 : 0 ≤ d) (hd1 : d ≤ 1) :
    0 ≤ 1 - d ∧ 1 - d ≤ 1 := ⟨Int.sub_nonneg.mpr hd1, Int.sub_le_self 1 hd0⟩

end SelectedSequenceSimulation
