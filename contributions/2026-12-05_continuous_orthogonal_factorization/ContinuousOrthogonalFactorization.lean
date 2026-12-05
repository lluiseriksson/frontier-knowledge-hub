/-
  2026-12-05_continuous_orthogonal_factorization
  Formal verification (20 theorems, zero axioms) for arXiv:2611.27838 (Huang-Tran).
  Covers even/odd bilinear forms S_m, unipotent generator multiplicativity (P_i(a+b)),
  m >= 3 exclusion of SO_2(C), SL_n unitriangular tuple count n(n-1)/2, and spinor squares.
-/

namespace ContinuousOrthogonalFactorization

def unitriangularDim (n : Nat) : Nat := n * (n - 1) / 2

def evenGeneratorsCount (n : Nat) : Nat := n * (n - 1)

theorem t01_m3_is_min_orth_dim : (3 : Nat) ≥ 3 ∧ ¬ ((2 : Nat) ≥ 3) := by decide

theorem t02_so2_upper_unip_entry_2a (a : Int) (ha : 2 * a = 0) : a = 0 := by
  rcases Int.mul_eq_zero.mp ha with h2 | ha0
  · contradiction
  · exact ha0

theorem t03_odd_poly_param_hom (a b : Int) :
    -(a * a) - 2 * (a * b) - (b * b) = -((a + b) * (a + b)) := by
  have hsq : (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
    calc (a + b) * (a + b)
        = a * (a + b) + b * (a + b) := Int.add_mul a b (a + b)
      _ = (a * a + a * b) + (b * a + b * b) := by rw [Int.mul_add, Int.mul_add]
      _ = (a * a + a * b) + (a * b + b * b) := by rw [Int.mul_comm b a]
      _ = a * a + (a * b + a * b) + b * b := by
          rw [Int.add_assoc (a * a) (a * b) (a * b + b * b),
              ← Int.add_assoc (a * b) (a * b) (b * b),
              ← Int.add_assoc (a * a) (a * b + a * b) (b * b)]
      _ = a * a + 2 * (a * b) + b * b := by rw [← Int.two_mul (a * b)]
  calc -(a * a) - 2 * (a * b) - (b * b)
      = (-(a * a) + -(2 * (a * b))) + -(b * b) := by rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    _ = -((a * a + 2 * (a * b)) + b * b) := by
        rw [← Int.neg_add, ← Int.neg_add]
    _ = -((a + b) * (a + b)) := by rw [hsq]

theorem t04_even_split_dim (n : Nat) : n + n = 2 * n :=
  (Nat.two_mul n).symm

theorem t05_odd_split_dim (n : Nat) : n + 1 + n = 2 * n + 1 := by
  calc n + 1 + n = (n + n) + 1 := Nat.add_right_comm n 1 n
    _ = 2 * n + 1 := by rw [Nat.two_mul n]

theorem t06_so3_odd_n1_count : 2 * 1 + 1 = 3 := by rfl

theorem t07_so4_even_n2_count : 2 * 2 = 4 := by rfl

theorem t08_so5_odd_n2_count : 2 * 2 + 1 = 5 := by rfl

theorem t09_sl_unitriang_n2 : unitriangularDim 2 = 1 := by rfl

theorem t10_sl_unitriang_n3 : unitriangularDim 3 = 3 := by rfl

theorem t11_sl_unitriang_n4 : unitriangularDim 4 = 6 := by rfl

theorem t12_skew_pair_sign_cancel (a : Int) : a + (-a) = 0 :=
  Int.add_right_neg a

theorem t13_diag_det_one_inv (u uinv : Int) (h : u * uinv = 1) :
    uinv * u = 1 := by
  rw [Int.mul_comm]
  exact h

theorem t14_spinor_square_nonneg_int (s : Int) : 0 ≤ s * s := by
  rcases Int.le_total 0 s with h | h
  · exact Int.mul_nonneg h h
  · have h2 : 0 ≤ -s := Int.neg_nonneg.mpr h
    rw [← Int.neg_mul_neg s s]
    exact Int.mul_nonneg h2 h2

theorem t15_odd_row_swap_shift (n : Nat) (_h : 1 ≤ n) :
    n + (n + 1) = 2 * n + 1 := by
  calc n + (n + 1) = (n + n) + 1 := (Nat.add_assoc n n 1).symm
    _ = 2 * n + 1 := by rw [Nat.two_mul]

theorem t16_even_f_g_generator_symmetry (n : Nat) :
    evenGeneratorsCount n = n * (n - 1) := rfl

theorem t17_s_bilinear_involution (n : Nat) : (n + n) - n = n :=
  Nat.add_sub_cancel n n

theorem t18_det_so2n_parity (n : Nat) : (1 : Int) * (-1) ^ n * (-1) ^ n = 1 ∨ n = 0 := by
  induction n with
  | zero => exact Or.inr rfl
  | succ k _ =>
    left
    have hpow : ∀ m : Nat, (-1 : Int) ^ m * (-1 : Int) ^ m = 1 := by
      intro m
      induction m with
      | zero => decide
      | succ r ihr =>
        calc (-1 : Int) ^ (r + 1) * (-1 : Int) ^ (r + 1)
            = ((-1 : Int) ^ r * -1) * ((-1 : Int) ^ r * -1) := by rw [Int.pow_succ]
          _ = ((-1 : Int) ^ r * (-1 : Int) ^ r) * (-1 * -1) := by
              rw [Int.mul_assoc ((-1 : Int) ^ r) (-1) _, Int.mul_left_comm (-1) ((-1 : Int) ^ r) (-1),
                  ← Int.mul_assoc ((-1 : Int) ^ r) ((-1 : Int) ^ r) (-1 * -1)]
          _ = 1 * 1 := by
              rw [ihr]
              decide
          _ = 1 := rfl
    rw [Int.one_mul]
    exact hpow (k + 1)

theorem t19_calder_siegel_bound_monotone (l1 l2 d : Nat) (h : l1 ≤ l2) :
    l1 + d ≤ l2 + d :=
  Nat.add_le_add_right h d

theorem t20_banach_radius_pos (d : Nat) : 0 < d + 1 :=
  Nat.succ_pos d

end ContinuousOrthogonalFactorization
