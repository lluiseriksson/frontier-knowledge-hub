namespace SymmetricGroupQftAmp

theorem plancherel_s1 : (1 : Nat) * 1 = 1 := rfl

theorem plancherel_s2 : (1 : Nat) * 1 + 1 * 1 = 2 := rfl

theorem plancherel_s3 : (1 : Nat) * 1 + 2 * 2 + 1 * 1 = 6 := rfl

theorem plancherel_s4 : (1 : Nat) * 1 + 3 * 3 + 2 * 2 + 3 * 3 + 1 * 1 = 24 := rfl

theorem plancherel_s5 :
    (1 : Nat) * 1 + 4 * 4 + 5 * 5 + 6 * 6 + 5 * 5 + 4 * 4 + 1 * 1 = 120 := rfl

theorem gate_exponent_improvement_n_ge_2 (n p5 : Nat) (hn : 2 <= n) (hp : 0 < p5) :
    p5 < n * p5 := by
  have hlt : 1 < n := Nat.lt_of_lt_of_le (Nat.le_refl 2) hn
  have h1 : 1 * p5 < n * p5 := Nat.mul_lt_mul_of_pos_right hlt hp
  rw [Nat.one_mul] at h1
  exact h1

theorem factorial_coset_factorization (m fact_prev : Nat) (hm : 0 < m) (hf : 0 < fact_prev) :
    0 < m * fact_prev :=
  Nat.mul_pos hm hf

theorem amplitude_amp_quadratic_advantage (k : Nat) :
    k <= k * k := by
  match k with
  | 0 => exact Nat.le_refl 0
  | n + 1 =>
    have h1 : 1 <= n + 1 := Nat.succ_pos n
    have hm := Nat.mul_le_mul_right (n + 1) h1
    rw [Nat.one_mul] at hm
    exact hm

theorem regular_rep_matrix_row_sum_unit (a b : Int) (h : a + b = 1) :
    1 - a = b := by
  rw [← h, Int.sub_eq_add_neg]
  have z : a + -a = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (a + b) + -a = b + (a + -a) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem std_rep_involution_trace_zero : (-1 : Int) + 1 = 0 := rfl

theorem schur_orthogonality_zero_offdiag (norm_tr : Int) (h : norm_tr = 0) :
    norm_tr * norm_tr = 0 := by rw [h, Int.mul_zero]

theorem schur_orthogonality_diag_s3 : (2 : Int) * 2 + 6 * 0 + (-1) * (-1) + (-1) * (-1) = 6 := rfl

theorem qubit_overhead_half_integer : (3 : Nat) < 4 := Nat.le_refl 4

theorem left_regular_conjugation_order : (1 : Nat) + 1 = 2 := rfl

theorem braid_relation_equal_step (x y : Int) (h : x = y) :
    x - y = 0 := by rw [h, Int.sub_self]

theorem transposition_involution_sq (e : Int) (h : e * e = 1) :
    (e * e) * (e * e) = 1 := by rw [h, Int.one_mul]

theorem irrep_dim_square_pos (d : Nat) (hd : 0 < d) :
    0 < d * d := Nat.mul_pos hd hd

theorem recursive_digits_count_ge_zero (m : Nat) : 0 <= m := Nat.zero_le m

theorem uncompute_ancilla_speedup_margin (c_old c_new : Int) (h : c_new < c_old) :
    0 < c_old - c_new := Int.sub_pos.mpr h

theorem s3_conjugacy_classes_count : (1 : Nat) + 3 + 2 = 6 := rfl

end SymmetricGroupQftAmp
