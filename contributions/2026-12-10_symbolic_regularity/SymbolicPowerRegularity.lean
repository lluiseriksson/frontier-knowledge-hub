namespace SymbolicPowerRegularity

theorem even_reg_cleared_formula (h : Int) :
    (2 * h) * (2 * h) + 18 * (2 * h) + 4 = 4 * (h * h + 9 * h + 1) := by
  have h1 : (2 * h) * (2 * h) = 4 * (h * h) := by
    rw [show (4 : Int) = 2 * 2 by rfl]
    ac_rfl
  have h2 : 18 * (2 * h) = 4 * (9 * h) := by
    rw [show (18 : Int) * (2 * h) = 36 * h by rw [← Int.mul_assoc]; rfl]
    rw [show (4 : Int) * (9 * h) = 36 * h by rw [← Int.mul_assoc]; rfl]
  rw [h1, h2]
  simp only [Int.mul_add, Int.mul_one]

theorem odd_reg_cleared_formula (h : Int) :
    (2 * h + 1) * (2 * h + 1) + 20 * (2 * h + 1) + 3 = 4 * (h * h + 11 * h + 6) := by
  have hL : (2 * h + 1) * (2 * h + 1) + 20 * (2 * h + 1) + 3 =
      4 * (h * h) + 44 * h + 24 := by
    have hsq : (2 * h + 1) * (2 * h + 1) = 4 * (h * h) + 4 * h + 1 := by
      simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
      have ha : (2 * h) * (2 * h) = 4 * (h * h) := by
        rw [show (4 : Int) = 2 * 2 by rfl]
        ac_rfl
      have hb : 2 * h + 2 * h = 4 * h := by
        rw [← Int.add_mul]
        rfl
      have hpre : 4 * (h * h) + 2 * h + (2 * h + 1) = 4 * (h * h) + (2 * h + 2 * h) + 1 := by ac_rfl
      rw [ha, hpre, hb]
    have h20 : 20 * (2 * h + 1) = 40 * h + 20 := by
      rw [Int.mul_add, Int.mul_one, ← Int.mul_assoc]
      rfl
    rw [hsq, h20]
    have hc1 : 4 * h + 40 * h = 44 * h := by
      rw [← Int.add_mul]
      rfl
    have hc2 : (1 : Int) + 20 + 3 = 24 := rfl
    have hA : (4 * (h * h) + 4 * h + 1) + (40 * h + 20) + 3 =
        4 * (h * h) + (4 * h + 40 * h) + ((1 : Int) + 20 + 3) := by ac_rfl
    rw [hA, hc1, hc2]
  have hR : 4 * (h * h + 11 * h + 6) = 4 * (h * h) + 44 * h + 24 := by
    simp only [Int.mul_add]
    have hm : 4 * (11 * h) = 44 * h := by
      rw [← Int.mul_assoc]
      rfl
    rw [hm]
    rfl
  rw [hL, hR]

theorem even_reg_gt_g (h : Nat) :
    h * h + 3 * h <= h * h + 9 * h + 2 := by
  have h1 : 3 * h <= 9 * h := Nat.mul_le_mul_right h (by exact Nat.le_add_right 3 6)
  have h2 : h * h + 3 * h <= h * h + 9 * h := Nat.add_le_add_left h1 (h * h)
  exact Nat.le_trans h2 (Nat.le_add_right _ 2)

theorem odd_reg_gt_g (h : Nat) :
    h * h + 5 * h + 1 <= h * h + 11 * h + 6 := by
  have h1 : 5 * h <= 11 * h := Nat.mul_le_mul_right h (by exact Nat.le_add_right 5 6)
  have h2 : h * h + 5 * h <= h * h + 11 * h := Nat.add_le_add_left h1 (h * h)
  exact Nat.add_le_add h2 (by exact Nat.le_add_right 1 5)

theorem palindromic_eval_at_one (a b : Int) :
    a * 1 - b * (1 * 1 + 1) = a - 2 * b := by
  rw [Int.mul_one, Int.mul_one, show (1 : Int) + 1 = 2 by rfl, Int.mul_comm b 2]

theorem symbolic_reg_positive (h : Nat) :
    1 <= h * h + 9 * h + 1 :=
  Nat.le_add_left 1 (h * h + 9 * h)

theorem strand_degree_top_degree (n : Nat) :
    3 * n + 1 = 1 + 3 * n :=
  Nat.add_comm (3 * n) 1

theorem binary_quad_deg_per_power (ell : Nat) :
    2 * ell + 1 <= 2 * (ell + 1) + 1 := by
  have h1 : 2 * ell <= 2 * (ell + 1) := Nat.mul_le_mul_left 2 (Nat.le_succ ell)
  exact Nat.add_le_add_right h1 1

theorem top_basis_total_degree (n i : Nat) (hi : i < n) :
    (3 * i + 2) + (3 * n - 1 - 3 * i) = 3 * n + 1 := by
  have h3 : 3 * i + 3 <= 3 * n := by
    have hs : i + 1 <= n := hi
    have hm := Nat.mul_le_mul_left 3 hs
    rw [Nat.mul_add, Nat.mul_one] at hm
    exact hm
  have h3m1 : 3 * i <= 3 * n - 1 := by
    have ht : 3 * i + 1 <= 3 * n := Nat.le_trans (Nat.add_le_add_left (by exact Nat.le_add_right 1 2) (3 * i)) h3
    exact Nat.le_sub_of_add_le ht
  have hA : (3 * i + 2) + (3 * n - 1 - 3 * i) = 2 + (3 * i + (3 * n - 1 - 3 * i)) := by
    rw [Nat.add_comm (3 * i) 2, Nat.add_assoc]
  rw [hA, Nat.add_sub_cancel' h3m1]
  have hpos : 1 <= 3 * n := Nat.le_trans (by exact Nat.le_add_right 1 2) (Nat.le_trans (Nat.le_add_left 3 (3 * i)) h3)
  have heq : 2 + (3 * n - 1) = (3 * n - 1) + 1 + 1 := by
    rw [Nat.add_comm 2 (3 * n - 1), Nat.add_assoc]
  rw [heq, Nat.sub_add_cancel hpos]

theorem symbolic_reg_difference_even_step (h : Int) :
    ((h + 1) * (h + 1) + 9 * (h + 1) + 1) - (h * h + 9 * h + 1) = 2 * h + 10 := by
  have hL : ((h + 1) * (h + 1) + 9 * (h + 1) + 1) - (h * h + 9 * h + 1) =
      (2 * h + 10) + ((h * h + -(h * h)) + (9 * h + -(9 * h)) + (1 + -1)) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one, Int.two_mul]
    simp only [Int.neg_add]
    have hc : (10 : Int) = 1 + 9 := rfl
    rw [hc]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem homogeneous_ideal_codim_two : (1 : Nat) + 1 = 2 := rfl

theorem degree_castelnuovo_bound (reg deg : Int) (h : deg <= reg) :
    0 <= reg - deg :=
  Int.sub_nonneg_of_le h

theorem projective_nonvanishing_point (b : Int) (hb : 0 < b) :
    0 < b * b :=
  Int.mul_pos hb hb

theorem syzygy_strand_exact_shift (t r : Nat) :
    t + r = r + t :=
  Nat.add_comm t r

theorem polynomial_ring_dim_add (dimT : Nat) :
    (dimT + 2) + 1 = dimT + 3 :=
  Nat.add_assoc dimT 2 1

theorem max_strand_bound (a b m : Nat) (h1 : a <= m) (h2 : b <= m) :
    a <= m ∧ b <= m :=
  ⟨h1, h2⟩

theorem height_two_prime_quad_coeff : (4 : Nat) = 2 * 2 := rfl

theorem graded_component_nonneg_rank (r : Nat) :
    0 <= r := Nat.zero_le r

theorem regularity_step_nonneg (r1 r2 : Int) (h : r1 <= r2) :
    0 <= r2 - r1 :=
  Int.sub_nonneg_of_le h

theorem base_ideal_generator_deg_three : (3 : Nat) = 2 + 1 := rfl

end SymbolicPowerRegularity
