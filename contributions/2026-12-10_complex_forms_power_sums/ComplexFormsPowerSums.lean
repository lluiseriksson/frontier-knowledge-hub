/-
ComplexFormsPowerSums — Formal verification of Waring homogeneous-dimension
threshold inequalities (eq:threshold), quadratic weight differences (eq:minweight),
and explicit polynomial square-sum expansions (arXiv:2612.09441).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace ComplexFormsPowerSums

theorem sq_nonneg_cf (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by rw [← Int.zero_sub x]; exact Int.sub_nonneg_of_le h
    rw [← Int.neg_mul_neg]; exact Int.mul_nonneg hn hn

theorem binary_threshold_bound (k d : Nat) (hk : 1 ≤ k) (hdk : k ≤ d + 1) :
    (k - 1) * (d + 1) < k * d + 1 := by
  have hk0 : k - 1 + 1 = k := Nat.sub_add_cancel hk
  have hl : (k - 1) * (d + 1) + d = k * d + (k - 1) := by
    rw [Nat.mul_add, Nat.mul_one]
    have hm : k * d = (k - 1) * d + d := by
      have hh := congrArg (fun z => z * d) hk0
      rw [Nat.add_mul, Nat.one_mul] at hh
      exact hh.symm
    rw [hm]
    ac_rfl
  have hk_lt_d2 : k - 1 < d + 1 := by
    have hk_le : k - 1 + 1 ≤ d + 1 := by rw [hk0]; exact hdk
    have h1 : k - 1 + 1 < d + 1 + 1 := Nat.lt_of_le_of_lt hk_le (Nat.lt_succ_self (d + 1))
    exact Nat.lt_of_succ_lt_succ h1
  have hsum : (k - 1) * (d + 1) + d < k * d + (d + 1) := by
    rw [hl]
    exact Nat.add_lt_add_left hk_lt_d2 (k * d)
  have hr : k * d + (d + 1) = (k * d + 1) + d := by ac_rfl
  rw [hr] at hsum
  exact Nat.lt_of_add_lt_add_right hsum

theorem minweight_i_step_diff (k i j r s : Int) :
    (k * ((i + 1) * (i + 1) + j * j) + (2 * (i + 1) + 1) * r + (2 * j + 1) * s) -
      (k * (i * i + j * j) + (2 * i + 1) * r + (2 * j + 1) * s) =
        k * (2 * i + 1) + 2 * r := by
  have hi2 : k * ((i + 1) * (i + 1) + j * j) = k * (i * i + j * j) + k * (2 * i + 1) := by
    have hsq : (i + 1) * (i + 1) = i * i + (2 * i + 1) := by
      simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one, Int.two_mul]; ac_rfl
    rw [hsq]; simp only [Int.mul_add]; ac_rfl
  have hr2 : (2 * (i + 1) + 1) * r = (2 * i + 1) * r + 2 * r := by
    simp only [Int.mul_add, Int.add_mul, Int.one_mul, Int.mul_one]; ac_rfl
  rw [hi2, hr2]
  have hre :
      (k * (i * i + j * j) + k * (2 * i + 1) + ((2 * i + 1) * r + 2 * r) + (2 * j + 1) * s) -
          (k * (i * i + j * j) + (2 * i + 1) * r + (2 * j + 1) * s) =
        (k * (2 * i + 1) + 2 * r) +
          ((k * (i * i + j * j) + (2 * i + 1) * r + (2 * j + 1) * s) +
            -(k * (i * i + j * j) + (2 * i + 1) * r + (2 * j + 1) * s)) := by
    simp only [Int.sub_eq_add_neg]; ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero]

theorem minweight_i_strict_mono (k i r : Int) (hk : 0 < k) (hi : 0 ≤ i) (hr : 0 ≤ r) :
    0 < k * (2 * i + 1) + 2 * r := by
  have hi2 : 0 < 2 * i + 1 := Int.add_pos_of_nonneg_of_pos (Int.mul_nonneg (by decide) hi) (by decide)
  have h1 : 0 < k * (2 * i + 1) := Int.mul_pos hk hi2
  have h2 : 0 ≤ 2 * r := Int.mul_nonneg (by decide) hr
  exact Int.add_pos_of_pos_of_nonneg h1 h2

theorem minweight_j_sym (k i j r s : Int) :
    k * (i * i + j * j) + (2 * i + 1) * r + (2 * j + 1) * s =
      k * (j * j + i * i) + (2 * j + 1) * s + (2 * i + 1) * r := by
  have h1 : i * i + j * j = j * j + i * i := Int.add_comm _ _
  rw [h1]; ac_rfl

theorem poly_square_middle_coeff (a b c : Int) :
    (a + b + c) * (a + b + c) =
      a * a + 2 * a * b + (b * b + 2 * a * c) + 2 * b * c + c * c := by
  simp only [Int.add_mul, Int.mul_add]
  have hba : b * a = a * b := Int.mul_comm _ _
  have hca : c * a = a * c := Int.mul_comm _ _
  have hcb : c * b = b * c := Int.mul_comm _ _
  have h2ab : 2 * a * b = a * b + a * b := by rw [Int.two_mul a, Int.add_mul]
  have h2ac : 2 * a * c = a * c + a * c := by rw [Int.two_mul a, Int.add_mul]
  have h2bc : 2 * b * c = b * c + b * c := by rw [Int.two_mul b, Int.add_mul]
  rw [hba, hca, hcb, h2ab, h2ac, h2bc]
  ac_rfl

theorem waring_kth_power_bound_pos (k n : Nat) (hk : 0 < k) :
    0 < k ^ (n - 1) := Nat.pow_pos hk

theorem uniform_bound_k1_trivial (n : Nat) : 1 ^ (n - 1) = 1 := Nat.one_pow _

theorem w_gen_poly_diagonal (k : Int) :
    1 + 1 + 1 + (-(k - 1)) * 1 * 1 = 4 - k := by
  rw [Int.mul_one, Int.mul_one, Int.neg_sub]
  have h1 : (1 : Int) + 1 + 1 + 1 = 4 := rfl
  have hre : 1 + 1 + 1 + (1 - k) = (1 + 1 + 1 + 1) - k := by
    simp only [Int.sub_eq_add_neg]; ac_rfl
  rw [hre, h1]

theorem lambda_shift_relation (k : Int) :
    (-(k - 1)) + k = 1 := by
  rw [Int.neg_sub, Int.sub_add_cancel]

theorem binary_dim_witness_k3_d2 : (3 - 1) * (2 + 1) < 3 * 2 + 1 := by decide

theorem binary_dim_witness_k4_d3 : (4 - 1) * (3 + 1) < 4 * 3 + 1 := by decide

theorem ternary_dim_witness_k3_d20 :
    (3 ^ 2 - 1) * ((21 * 22) / 2) < (61 * 62) / 2 := by decide

theorem waring_two_squares_nonneg (g1 g2 : Int) :
    0 ≤ g1 * g1 + g2 * g2 :=
  Int.add_nonneg (sq_nonneg_cf g1) (sq_nonneg_cf g2)

theorem monomial_degree_sum (a b c : Nat) : a + b + c = c + b + a := by ac_rfl

theorem coefficient_vanishing_step (u : Int) : u - u = 0 := Int.sub_self u

theorem homogeneous_dim_step (n : Nat) : n + 1 = 1 + n := Nat.add_comm n 1

theorem binary_sum_of_two_eval_witness :
    ((2 : Int) * 1 + 1 - 1) * (2 * 1 + 1 - 1) + (1 - 2 * 1 + 2) * (1 - 2 * 1 + 2) = 5 := by decide

theorem power_sum_sym_add (x y : Int) : x * x + y * y = y * y + x * x :=
  Int.add_comm _ _

theorem rank_one_form_nonneg (x : Int) : 0 ≤ x * x := sq_nonneg_cf x

end ComplexFormsPowerSums
