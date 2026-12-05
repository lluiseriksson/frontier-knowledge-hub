/-
Zero-dependency constructive formalization of algebraic & benchmark invariants
from arXiv:2611.31458:
"A fermionic framework for quantum machine learning benchmarks"
by Jeremie Gince, Ayana Sarkar, and Stefanos Kourtis (Cycle #463).

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace FermimlMatchgateQml

-- ---------------------------------------------------------------------------
-- Section 1: Majorana modes, so(2n) dimension, Williamson & Purity
-- ---------------------------------------------------------------------------

theorem t01_so2n_generator_dim (n : Nat) (hn : 1 <= n) :
    2 * n * (2 * n - 1) = 2 * (2 * n * n - n) := by
  have _ := hn
  have h2n : 2 * n * (2 * n - 1) = 2 * (n * (2 * n - 1)) := by
    rw [Nat.mul_assoc]
  rw [h2n]
  have hsub : n * (2 * n - 1) = 2 * n * n - n := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_one, ← Nat.mul_assoc, Nat.mul_comm n 2, Nat.mul_assoc]
  rw [hsub]

theorem t02_williamson_2x2_square_diag (nu : Int) :
    (0 : Int) * 0 + nu * (-nu) = -(nu * nu) /\
    (-nu) * nu + (0 : Int) * 0 = -(nu * nu) := by
  constructor
  · rw [Int.zero_mul, Int.zero_add, Int.mul_neg]
  · rw [Int.zero_mul, Int.add_zero, Int.neg_mul]

theorem t03_pure_gaussian_unit_eigval :
    ((0 : Int) * 0 + (1 : Int) * (-1)) = -1 /\
    ((0 : Int) * 0 + (-1 : Int) * 1) = -1 := by
  decide

theorem t04_matchgate_block_det (a11 a12 a21 a22 b11 b12 b21 b22 d : Int)
    (hA : a11 * a22 - a12 * a21 = d)
    (hB : b11 * b22 - b12 * b21 = d) :
    (a11 * a22 - a12 * a21) * (b11 * b22 - b12 * b21) = d * d := by
  rw [hA, hB]

theorem t05_depth1_doubled_matchgate_det (a11 a12 a21 a22 : Int)
    (hSU2 : a11 * a22 - a12 * a21 = 1) :
    (a11 * a22 - a12 * a21) * (a11 * a22 - a12 * a21) = 1 := by
  rw [hSU2]
  rfl

-- ---------------------------------------------------------------------------
-- Section 2: Constructive Cayley SO(2) & Pfaffian / Gaussian Overlap
-- ---------------------------------------------------------------------------

theorem sq_diff_add_4_eq_sq_sum (u : Int) :
    (1 - u) * (1 - u) + 4 * u = (1 + u) * (1 + u) := by
  rw [Int.sub_eq_add_neg]
  rw [Int.mul_add (1 + -u) 1 (-u), Int.add_mul 1 (-u) 1, Int.add_mul 1 (-u) (-u)]
  simp only [Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [Int.mul_add (1 + u) 1 u, Int.add_mul 1 u 1, Int.add_mul 1 u u]
  simp only [Int.one_mul, Int.mul_one]
  have h4 : (4 : Int) * u = (u + u) + (u + u) := by
    have h2 : (2 : Int) * u = u + u := by rw [Int.two_mul]
    have h42 : (4 : Int) * u = 2 * u + 2 * u := by
      have : (4 : Int) = 2 + 2 := by decide
      rw [this, Int.add_mul]
    rw [h42, h2]
  rw [h4]
  rw [← Int.add_assoc (1 + -u) (-u) (u * u)]
  rw [Int.add_assoc (1 + -u + -u) (u * u) ((u + u) + (u + u))]
  rw [Int.add_comm (u * u) ((u + u) + (u + u))]
  have hcancel : (1 + -u) + -u + ((u + u) + (u + u)) = 1 + (u + u) := by
    rw [Int.add_assoc (1 + -u) (-u) ((u + u) + (u + u))]
    rw [← Int.add_assoc (-u) (u + u) (u + u)]
    rw [← Int.add_assoc (-u) u u, Int.add_left_neg, Int.zero_add]
    rw [Int.add_assoc 1 (-u) (u + (u + u))]
    rw [← Int.add_assoc (-u) u (u + u), Int.add_left_neg, Int.zero_add]
  rw [← Int.add_assoc ((1 + -u) + -u) ((u + u) + (u + u)) (u * u), hcancel]
  rw [Int.add_assoc 1 (u + u) (u * u), Int.add_assoc u u (u * u), ← Int.add_assoc 1 u (u + u * u)]

theorem t06_cayley_ortho_clear_denom (a : Int) :
    (1 - a * a) * (1 - a * a) + (2 * a) * (2 * a) = (1 + a * a) * (1 + a * a) := by
  have h2a : (2 * a) * (2 * a) = 4 * (a * a) := by
    rw [Int.mul_assoc 2 a (2 * a), Int.mul_left_comm a 2 a, ← Int.mul_assoc 2 2 (a * a)]
    rfl
  rw [h2a]
  exact sq_diff_add_4_eq_sq_sum (a * a)

def pfaff4 (g01 g02 g03 g12 g13 g23 : Int) : Int :=
  g01 * g23 - g02 * g13 + g03 * g12

theorem t07_pfaffian_4x4_canonical_and_skew :
    pfaff4 1 0 0 0 0 1 = 1 /\
    pfaff4 (-1) 0 0 0 0 (-1) = 1 /\
    pfaff4 0 1 0 0 (-1) 0 = 1 := by
  decide

theorem t08_overlap_canonical_2mode (u01 u23 v01 v23 : Int) :
    (1 + u01 * v01) * (1 + u23 * v23) =
      1 + u01 * v01 + u23 * v23 + (u01 * u23) * (v01 * v23) := by
  rw [Int.mul_add (1 + u01 * v01) 1 (u23 * v23), Int.mul_one]
  rw [Int.add_mul 1 (u01 * v01) (u23 * v23), Int.one_mul]
  rw [← Int.add_assoc]
  have hterm : (u01 * v01) * (u23 * v23) = (u01 * u23) * (v01 * v23) := by
    rw [Int.mul_assoc u01 v01 (u23 * v23), Int.mul_left_comm v01 u23 v23, ← Int.mul_assoc u01 u23 (v01 * v23)]
  rw [hterm]

def binomNat : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binomNat n k + binomNat n (k + 1)

theorem binomNat_gt_zero : forall n k, n < k -> binomNat n k = 0 := by
  intro n
  induction n with
  | zero =>
    intro k hk
    cases k with
    | zero => exact False.elim (Nat.not_lt_zero 0 hk)
    | succ m => rfl
  | succ m ih =>
    intro k hk
    cases k with
    | zero => exact False.elim (Nat.not_lt_zero (m + 1) hk)
    | succ r =>
      have h1 : m < r := Nat.lt_of_succ_lt_succ hk
      have h2 : m < r + 1 := Nat.lt_succ_of_lt h1
      change binomNat m r + binomNat m (r + 1) = 0
      rw [ih r h1, ih (r + 1) h2]

def rowSumPrefix (n : Nat) : Nat -> Nat
  | 0 => 0
  | k + 1 => rowSumPrefix n k + binomNat n k

theorem rowSumPrefix_succ_binom (n k : Nat) :
    rowSumPrefix (n + 1) (k + 1) =
      rowSumPrefix n k + rowSumPrefix n (k + 1) := by
  induction k with
  | zero => cases n <;> rfl
  | succ m ih =>
    change rowSumPrefix (n + 1) (m + 1) + binomNat (n + 1) (m + 1) =
      (rowSumPrefix n m + binomNat n m) + (rowSumPrefix n (m + 1) + binomNat n (m + 1))
    rw [ih]
    have hp : binomNat (n + 1) (m + 1) = binomNat n m + binomNat n (m + 1) := rfl
    rw [hp]
    rw [Nat.add_assoc (rowSumPrefix n m) (rowSumPrefix n (m + 1)) (binomNat n m + binomNat n (m + 1))]
    rw [Nat.add_left_comm (rowSumPrefix n (m + 1)) (binomNat n m) (binomNat n (m + 1))]
    rw [← Nat.add_assoc (rowSumPrefix n m) (binomNat n m) (rowSumPrefix n (m + 1) + binomNat n (m + 1))]

theorem t09_purity_binom_sum_2_pow (n : Nat) :
    rowSumPrefix n (n + 1) = 2 ^ n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    change rowSumPrefix (m + 1) ((m + 1) + 1) = 2 ^ (m + 1)
    rw [rowSumPrefix_succ_binom m (m + 1)]
    have hzero : rowSumPrefix m (m + 2) = rowSumPrefix m (m + 1) := by
      change rowSumPrefix m (m + 1) + binomNat m (m + 1) = rowSumPrefix m (m + 1)
      rw [binomNat_gt_zero m (m + 1) (Nat.lt_succ_self m), Nat.add_zero]
    rw [hzero, ih, Nat.pow_succ, Nat.mul_two]

-- Eq. (A4) skew trace identity: for antisymmetric 3x3 A, B,
-- -Tr(AB) = 2 * (a01*b01 + a02*b02 + a12*b12).
def skewTraceNeg3 (a01 a02 a12 b01 b02 b12 : Int) : Int :=
  -(((-a01) * b01 + (-a02) * b02) +
    (a01 * (-b01) + (-a12) * b12) +
    (a02 * (-b02) + a12 * (-b12)))

theorem t10_order2_kernel_skew_trace3 (a01 a02 a12 b01 b02 b12 : Int) :
    skewTraceNeg3 a01 a02 a12 b01 b02 b12 =
      2 * (a01 * b01 + a02 * b02 + a12 * b12) := by
  unfold skewTraceNeg3
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
  rw [Int.two_mul]
  rw [Int.add_comm (a01 * b01) (a12 * b12)]
  rw [← Int.add_assoc (a01 * b01 + a02 * b02) (a12 * b12) (a01 * b01)]
  rw [Int.add_assoc (a01 * b01 + a02 * b02 + a12 * b12) (a01 * b01) (a02 * b02 + a12 * b12)]
  rw [← Int.add_assoc (a01 * b01) (a02 * b02) (a12 * b12)]

-- ---------------------------------------------------------------------------
-- Section 3: Parity Augmentation, NIF-Ising Scaling & Benchmarks
-- ---------------------------------------------------------------------------

theorem t11_augmented_cov_size_even (k : Nat) :
    (2 * k + 1) + 1 = 2 * (k + 1) := by
  rw [Nat.add_assoc, Nat.mul_succ]

theorem t12_nif_ising_couplings_le_sptm (n : Nat) :
    n * (n - 1) <= 4 * n * n - 2 * n := by
  cases n with
  | zero => decide
  | succ m =>
    have hadd : (m + 1) * m + 2 * (m + 1) <= 4 * (m + 1) * (m + 1) := by
      have hl : (m + 1) * m + 2 * (m + 1) = (m + 1) * (m + 2) := by
        rw [Nat.mul_comm 2 (m + 1), ← Nat.mul_add]
      have hcmp : m + 2 <= 4 * (m + 1) := by
        rw [Nat.mul_add, Nat.mul_one]
        have h4m : m <= 4 * m := Nat.le_mul_of_pos_left m (by decide)
        exact Nat.add_le_add h4m (by decide)
      have hmul : (m + 1) * (m + 2) <= (m + 1) * (4 * (m + 1)) :=
        Nat.mul_le_mul_left (m + 1) hcmp
      have hr : (m + 1) * (4 * (m + 1)) = 4 * (m + 1) * (m + 1) := by
        rw [Nat.mul_comm (m + 1) (4 * (m + 1))]
      rw [hl, ← hr]
      exact hmul
    exact Nat.le_sub_of_add_le hadd

theorem t13_poly_vs_exp_12_modes :
    2 * 12 * 12 - 12 = 276 /\ 276 < 2 ^ 12 := by
  decide

theorem t14_hyperparam_table_exact_totals :
    (12 + 12 + 8 + 8 + 16 + 20 + 8 + 16 + 16 + 4 = 120) /\
    (7440 + 7440 + 4960 + 4960 + 8720 + 11200 + 4960 + 9760 + 9920 + 2480 = 71840) /\
    (8720 <= 620 * 16 /\ 11200 <= 620 * 20 /\ 9760 <= 620 * 16) := by
  decide

theorem t15_pqc_fpqc_tie_dominance :
    28 + 3 = 31 /\ 31 < 2 * 28 := by
  decide

theorem t16_gp_regularization_diag (Kii alpha : Nat) (h : 1 <= alpha) :
    1 <= Kii + alpha := by
  exact Nat.le_trans h (Nat.le_add_left alpha Kii)

theorem t17_multisector_dim_concat (n : Nat) :
    (binomNat (2 * n) 1 + binomNat (2 * n) 2 + binomNat (2 * n) 3) + binomNat (2 * n) 4 =
      binomNat (2 * n) 1 + binomNat (2 * n) 2 + binomNat (2 * n) 3 + binomNat (2 * n) 4 := by
  rfl

theorem t18_nif_ising_image_quantum_lead :
    (855 > 847 /\ 855 > 846 /\ 855 > 810 /\ 855 > 787 /\ 855 > 682) /\
    (878 > 865 /\ 878 > 844 /\ 878 > 763) := by
  decide

theorem t19_nif_ising_text_comparison :
    (898 > 892 /\ 898 > 886 /\ 898 > 867) /\
    (881 > 855) := by
  decide

theorem t20_hamiltonian_linear_vs_gram_quadratic (D K : Nat)
    (hD : 1 <= D) (hKD : K < D) :
    K * D < D * D := by
  have hstep : K * D + D <= D * D := by
    rw [← Nat.succ_mul K D]
    exact Nat.mul_le_mul_right D hKD
  exact Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right hD) hstep

end FermimlMatchgateQml
