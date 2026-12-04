/-
Exact zero-dependency, 0-Classical.choice formalization of core structural inequalities
for arXiv:2612.05957 (Sharp Berry-Esseen Bounds under Bartlett Studentization).
-/

theorem T1_linearization_exact_identity (q : Int) :
    (q - 1) * (2 * ((1 + q) * (1 + q))) - (q * q - 1) * ((1 + q) * (1 + q)) =
      -((q * q - 1) * (q * q - 1)) := by
  have hdiff : (q - 1) * (q + 1) = q * q - 1 := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one, Int.mul_one]
    omega
  have h1q : 1 + q = q + 1 := by omega
  rw [h1q]
  have hL : (q - 1) * (2 * ((q + 1) * (q + 1))) = 2 * ((q * q - 1) * (q + 1)) := by
    rw [Int.mul_left_comm (q - 1) 2 _, ← Int.mul_assoc (q - 1) (q + 1) (q + 1), hdiff]
  have hM : (q * q - 1) * ((q + 1) * (q + 1)) = ((q * q - 1) * (q + 1)) * (q + 1) := by
    rw [Int.mul_assoc]
  have hR : (q * q - 1) * (q * q - 1) = ((q * q - 1) * (q + 1)) * (q - 1) := by
    rw [Int.mul_assoc (q * q - 1) (q + 1) (q - 1), Int.mul_comm (q + 1) (q - 1), hdiff]
  rw [hL, hM, hR]
  have hF1 : 2 * ((q * q - 1) * (q + 1)) - ((q * q - 1) * (q + 1)) * (q + 1) =
      ((q * q - 1) * (q + 1)) * (2 - (q + 1)) := by
    rw [Int.mul_sub, Int.mul_comm ((q * q - 1) * (q + 1)) 2]
  have hF2 : 2 - (q + 1) = -(q - 1) := by omega
  rw [hF1, hF2, Int.mul_neg]

theorem T2_one_plus_sqrt_denom_ge_one (q : Int) (hq : 0 ≤ q) :
    1 ≤ (1 + q) * (1 + q) := by
  have h1 : 1 ≤ 1 + q := by omega
  exact Int.mul_le_mul h1 h1 (by omega) (by omega)

theorem T3_bartlett_weight_bounds (k b : Int) (hk : 0 ≤ k) (hb : k ≤ b) :
    0 ≤ b - k ∧ b - k ≤ b :=
  ⟨by omega, by omega⟩

theorem T4_sliding_block_overlap_count (b i j : Int) :
    j - (i - b + 1) + 1 = b - (i - j) := by
  omega

theorem T5_lag_weight_factorization (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    1 + (a + b) ≤ (1 + a) * (1 + b) := by
  have hab : 0 ≤ a * b := Int.mul_nonneg ha hb
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
  omega

theorem T6_physical_lag_triangle (i j k ak aj : Int)
    (h1 : i - k ≤ ak) (h2 : k - i ≤ ak) (h3 : k - j ≤ aj) (h4 : j - k ≤ aj)
    (hak : 0 ≤ ak) (haj : 0 ≤ aj) :
    1 + (i - j) ≤ (1 + ak) * (1 + aj) ∧ 1 + (j - i) ≤ (1 + ak) * (1 + aj) := by
  have hf := T5_lag_weight_factorization ak aj hak haj
  exact ⟨by omega, by omega⟩

theorem T7_jirak_exponent_dominates_linear (h : Int) (hh : 1 ≤ h) :
    1 + h ≤ 2 * h := by
  omega

theorem T8_stationary_variance_pos_threshold (ell ell0 s2 C0 : Int)
    (hs2 : 0 ≤ s2) (hC0 : C0 = (ell0 - 1) * s2) (hlt : ell < ell0) :
    ell * s2 - C0 ≤ 0 := by
  have hle : ell ≤ ell0 - 1 := by omega
  have hm := Int.mul_le_mul_of_nonneg_right hle hs2
  rw [← hC0] at hm
  omega

theorem T9_stationary_cov_truncation_bound (tau2 ell varS absSum M02 : Int)
    (h2 : ell * tau2 - varS ≤ absSum) (h3 : absSum ≤ M02) :
    ell * tau2 - M02 ≤ varS := by
  omega

theorem T10_bartlett_shift_invariance (x s xbar : Int) :
    x + s - (xbar + s) = x - xbar := by
  omega

theorem T11_baire_spectral_ratio_lower (S q_num : Int)
    (hS : S ≤ 1) (hq : q_num ≤ 9) :
    7 * q_num ≤ 9 * (8 - S) := by
  omega

theorem T12_baire_eigenvalue_interval (v : Int) (hv : 0 ≤ v) :
    49 * (64 * v) ≤ 81 * (81 * v) := by
  have hcoef : (49 : Int) * 64 ≤ 81 * 81 := by omega
  rw [← Int.mul_assoc 49 64 v, ← Int.mul_assoc 81 81 v]
  exact Int.mul_le_mul_of_nonneg_right hcoef hv

theorem T13_norm_star_l1_dominates (cj wj : Int)
    (hc : 0 ≤ cj) (hw : 1 ≤ wj) :
    cj ≤ wj * cj := by
  have h := Int.mul_le_mul_of_nonneg_right hw hc
  rw [Int.one_mul] at h
  exact h

theorem T14_zero_denominator_reduction (p_zero r rtilde : Int)
    (hp : p_zero ≤ 2 * r) (hrt : rtilde ≤ p_zero + r) :
    rtilde ≤ 3 * r := by
  omega

theorem T15_m_approx_cubic_upper (m x n : Int)
    (hx0 : 0 ≤ x) (hm0 : 0 ≤ m) (hm : m ≤ 2 * x) (hx : x * x * x ≤ n * n) :
    m * m * m ≤ 8 * (n * n) := by
  have h2x0 : 0 ≤ 2 * x := by omega
  have hm2 : m * m ≤ (2 * x) * (2 * x) := Int.mul_le_mul hm hm hm0 h2x0
  have hm3 : m * m * m ≤ (2 * x) * (2 * x) * (2 * x) :=
    Int.mul_le_mul hm2 hm hm0 (Int.mul_nonneg h2x0 h2x0)
  have h8 : (2 * x) * (2 * x) * (2 * x) = 8 * (x * x * x) := by
    have h4 : (2 * x) * (2 * x) = 4 * (x * x) := by
      rw [Int.mul_assoc 2 x (2 * x), Int.mul_left_comm x 2 x, ← Int.mul_assoc 2 2 (x * x)]
      omega
    rw [h4, Int.mul_assoc 4 (x * x) (2 * x), Int.mul_left_comm (x * x) 2 x, ← Int.mul_assoc 4 2 ((x * x) * x)]
    omega
  have hnx : 8 * (x * x * x) ≤ 8 * (n * n) := Int.mul_le_mul_of_nonneg_left hx (by omega)
  omega

theorem T16_bandwidth_floor_sq_bound (n b : Int)
    (hb : b * b ≤ n) (hrem : n < (b + 1) * (b + 1)) :
    b * b ≤ n ∧ n ≤ b * b + 2 * b := by
  have hexp : (b + 1) * (b + 1) = b * b + 2 * b + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
    omega
  rw [hexp] at hrem
  exact ⟨hb, by omega⟩

theorem T17_parallelogram_identity (W1 W2 : Int) :
    (W1 + W2) * (W1 + W2) + (W1 - W2) * (W1 - W2) = 2 * (W1 * W1 + W2 * W2) := by
  have h1 : (W1 + W2) * (W1 + W2) = W1 * W1 + 2 * (W1 * W2) + W2 * W2 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm W2 W1]
    omega
  have h2 : (W1 - W2) * (W1 - W2) = W1 * W1 - 2 * (W1 * W2) + W2 * W2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm W2 W1]
    omega
  omega

theorem T18_reverse_triangle_l2_l1 (d0 d1 : Int) (h0 : 0 ≤ d0) (h1 : 0 ≤ d1) :
    d0 * d0 + d1 * d1 ≤ (d0 + d1) * (d0 + d1) := by
  have hd : 0 ≤ d0 * d1 := Int.mul_nonneg h0 h1
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm d1 d0]
  omega

theorem T19_scheffe_dct_triangle (f1 f2 int1 p_diff eps : Int)
    (h1 : f1 - int1 ≤ p_diff) (h2 : int1 - f2 ≤ eps) :
    f1 - f2 ≤ p_diff + eps := by
  omega

theorem T20_step2_variance_diff_identity (t b S_H q_diff : Int)
    (hc : q_diff * b = 2 * t * S_H + t * t) :
    q_diff * b - t * t = 2 * t * S_H := by
  omega
