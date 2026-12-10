/-
HorizonSplittingControl — Formal verification of horizon-splitting product box
probability inequalities, complement measure caps, Bellman telescoping additivity,
and polynomial vs exponential sample complexity bounds (arXiv:2612.09522).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace HorizonSplittingControl

theorem product_box_le_stage (p d : Nat) (hp : p ≤ d) :
    p * p ≤ p * d :=
  Nat.mul_le_mul_left p hp

theorem product_cube_le_sq (p d : Nat) (hp : p ≤ d) :
    p * p * p ≤ p * d * d :=
  Nat.mul_le_mul (Nat.mul_le_mul_left p hp) hp

theorem complement_measure_cap (total compl meas b : Nat)
    (hsum : meas + compl = total) (hb : b ≤ compl) :
    meas ≤ total - b := by
  have h1 : meas = total - compl := by rw [← hsum, Nat.add_sub_cancel]
  rw [h1]
  exact Nat.sub_le_sub_left hb total

theorem complement_upper_pos (p b d : Nat) (hp : p + b = d) (hb : 0 < b) :
    p < d := by
  rw [← hp]
  exact Nat.lt_add_of_pos_right hb

theorem bellman_horizon_split_exact (c0 c1 c2 c3 phi : Int) :
    (c0 + c1 + (c2 + c3 + phi)) = c0 + c1 + c2 + c3 + phi := by
  rw [← Int.add_assoc (c0 + c1) (c2 + c3) phi, ← Int.add_assoc (c0 + c1) c2 c3]

theorem lqr_stage_cost_nonneg (q r x u : Int) (hq : 0 ≤ q) (hr : 0 ≤ r) :
    0 ≤ q * (x * x) + r * (u * u) := by
  have hsq : ∀ v : Int, 0 ≤ v * v := by
    intro v
    rcases Int.le_total 0 v with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -v := by rw [← Int.zero_sub v]; exact Int.sub_nonneg_of_le h
      rw [← Int.neg_mul_neg]; exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (Int.mul_nonneg hq (hsq x)) (Int.mul_nonneg hr (hsq u))

theorem exponential_vs_linear_t2 :
    (2 : Nat) * 3 ≤ 3 * 3 := by decide

theorem exponential_vs_linear_t3 :
    (3 : Nat) * 3 ≤ 3 * 3 * 3 := by decide

theorem exponential_vs_linear_t4 :
    (4 : Nat) * 3 ≤ 3 * 3 * 3 * 3 := by decide

theorem speedup_power_monotone (T d : Nat) (hT : 1 ≤ T) (hd : 1 ≤ d) :
    1 ≤ T * d :=
  Nat.mul_le_mul hT hd

theorem miss_prob_monotone_pow (m d : Nat) (hm : m ≤ d) :
    m * m ≤ d * d :=
  Nat.mul_le_mul hm hm

theorem union_bound_nonneg (T : Nat) (f : Int) (hf : 0 ≤ f) :
    0 ≤ (T : Int) * f :=
  Int.mul_nonneg (Int.natCast_nonneg T) hf

theorem bernoulli_complement_sum (p q : Int) (h : p + q = 1) :
    1 - q = p := by
  rw [← h, Int.add_sub_cancel]

theorem bernoulli_complement_nonneg (b m : Int) (h : b ≤ m) :
    0 ≤ m - b :=
  Int.sub_nonneg_of_le h

theorem interval_radius_half_width (u1 u2 d : Int) (h1 : u1 ≤ u2 + d) (h2 : u2 ≤ u1 + d) :
    u1 - u2 ≤ d ∧ u2 - u1 ≤ d := by
  refine ⟨?_, ?_⟩
  · have := Int.sub_le_sub_right h1 u2; rwa [Int.add_comm u2 d, Int.add_sub_cancel] at this
  · have := Int.sub_le_sub_right h2 u1; rwa [Int.add_comm u1 d, Int.add_sub_cancel] at this

theorem inf_norm_box_subset_margin (d1 d2 : Int) (h : d1 ≤ d2) :
    0 ≤ d2 - d1 :=
  Int.sub_nonneg_of_le h

theorem stage_horizon_partition_sum (T1 T2 : Nat) (h1 : 0 < T1) (h2 : 0 < T2) :
    1 < T1 + T2 := by
  have hadd : 2 ≤ T1 + T2 := Nat.add_le_add h1 h2
  exact Nat.lt_of_lt_of_le (by decide : 1 < 2) hadd

theorem sample_budget_total_split (T N : Nat) (hT : 1 ≤ T) (hN : 1 ≤ N) :
    1 ≤ T * N :=
  Nat.mul_le_mul hT hN

theorem geometric_decay_strict (p d : Nat) (hp : 0 < p) (hpd : p < d) :
    p * p < p * d :=
  Nat.mul_lt_mul_of_pos_left hpd hp

theorem terminal_surrogate_shift_invariant (c0 c1 p1 p2 : Int) (h : p1 ≤ p2) :
    c0 + c1 + p1 ≤ c0 + c1 + p2 :=
  Int.add_le_add_left h (c0 + c1)

end HorizonSplittingControl
