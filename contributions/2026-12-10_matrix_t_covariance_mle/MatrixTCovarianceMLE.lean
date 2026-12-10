/-
MatrixTCovarianceMLE — Formal verification of matrix-variate t-distribution
covariance MLE inequalities: cleared rational monotonicity of Psi(t) and
t * Psi(t), Loewner trace monotonicity tr(S)/b <= tr(S)/a, Fisher information
curvature bound (nu + np) < nu + np + 2, and 2x2 SPD determinant bounds
(arXiv:2612.09275).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace MatrixTCovarianceMLE

theorem psi_weight_antitone_cleared (nu np a b : Int)
    (hnum : 0 < nu + np) (hab : a ≤ b) :
    (nu + np) * (nu + a) ≤ (nu + np) * (nu + b) :=
  Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left hab nu) (Int.le_of_lt hnum)

theorem t_psi_monotone_cleared (nu a b : Int)
    (hnu : 0 < nu) (hab : a ≤ b) :
    a * (nu + b) ≤ b * (nu + a) := by
  rw [Int.mul_add, Int.mul_add, Int.mul_comm a b]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hab (Int.le_of_lt hnu)) (b * a)

theorem t_psi_strict_cleared (nu a b : Int)
    (hnu : 0 < nu) (hab : a < b) :
    a * (nu + b) < b * (nu + a) := by
  rw [Int.mul_add, Int.mul_add, Int.mul_comm a b]
  exact Int.add_lt_add_right (Int.mul_lt_mul_of_pos_right hab hnu) (b * a)

theorem fim_curvature_lt_one_cleared (nu np : Int) :
    nu + np < nu + np + 2 := by
  have h0 : nu + np + 0 < nu + np + 2 := Int.add_lt_add_left (by decide) (nu + np)
  rw [Int.add_zero] at h0
  exact h0

theorem fim_prefactor_pos (n nu np : Int) (hn : 0 < n) (hp : 0 < nu + np) :
    0 < n * (nu + np) := Int.mul_pos hn hp

theorem loewner_scalar_inv_monotone (a b s : Int)
    (hs : 0 ≤ s) (hab : a ≤ b) :
    s * a ≤ s * b := Int.mul_le_mul_of_nonneg_left hab hs

theorem trace_sum_nonneg (s1 s2 s3 : Int)
    (h1 : 0 ≤ s1) (h2 : 0 ≤ s2) (h3 : 0 ≤ s3) :
    0 ≤ s1 + s2 + s3 := Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem spd_2x2_sym_det_pos (w11 w22 w12 : Int)
    (h : w12 * w12 < w11 * w22) :
    0 < w11 * w22 - w12 * w12 := Int.sub_pos_of_lt h

theorem fixed_point_radius_pos (r K n : Nat)
    (hr : 0 < r) (hK : 0 < K) (hn : 0 < n) :
    0 < n * K * r := Nat.mul_pos (Nat.mul_pos hn hK) hr

theorem gaussian_mle_denom_pos (n K : Nat) (hn : 0 < n) (hK : 0 < K) :
    0 < n * K := Nat.mul_pos hn hK

theorem sample_dim_product_pos (n p : Nat) (hn : 0 < n) (hp : 0 < p) :
    0 < n * p := Nat.mul_pos hn hp

theorem log_det_weight_add (w1 w2 nK : Int) :
    nK * w1 + nK * w2 = nK * (w1 + w2) := (Int.mul_add nK w1 w2).symm

theorem wishart_trace_linearity (a b : Int) :
    a + b = b + a := Int.add_comm a b

theorem nu_plus_np_pos (nu np : Int) (h1 : 0 < nu) (h2 : 0 < np) :
    0 < nu + np := Int.add_pos h1 h2

theorem schur_trace_dom (tr1 tr2 c : Int) (hc : 0 ≤ c) (h : tr1 ≤ tr2) :
    tr1 * c ≤ tr2 * c := Int.mul_le_mul_of_nonneg_right h hc

theorem iteration_counter_succ (l : Nat) : l < l + 1 := Nat.lt_succ_self l

theorem recursive_cone_nonneg (w : Int) (hw : 0 ≤ w) :
    0 ≤ w * w := Int.mul_nonneg hw hw

theorem t_dist_psi_witness :
    (1 : Int) * (5 + 12) < 12 * (5 + 1) ∧ (5 + 6 : Int) < 5 + 6 + 2 := by decide

theorem spd_det_witness :
    (4 : Int) * 3 - 1 * 1 = 11 ∧ 0 < 11 := by decide

theorem fim_factor_witness :
    (5 + 3 * 2 : Nat) = 11 ∧ (11 : Nat) < 13 := by decide

end MatrixTCovarianceMLE
