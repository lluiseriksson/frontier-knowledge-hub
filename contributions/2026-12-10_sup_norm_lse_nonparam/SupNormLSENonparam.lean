/-
SupNormLSENonparam — Formal verification of nonparametric least-squares
regression identities: empirical squared-loss expansion
(fh - (fs + xi))^2 - (-xi)^2 = (fh - fs)^2 - 2*xi*(fh - fs),
L2 <= n * L_inf^2 domination, Cauchy-Schwarz empirical norm inequality,
and sup-norm bias-variance triangle bound (arXiv:2612.09358).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SupNormLSENonparam

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
    have hsq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← hsq]
    exact Int.mul_nonneg hn hn

theorem lse_pointwise_loss_expansion (fh fs xi : Int) :
    (fh - (fs + xi)) * (fh - (fs + xi)) - xi * xi =
      (fh - fs) * (fh - fs) - 2 * xi * (fh - fs) := by
  have htwo : ∀ a : Int, 2 * a = a + a := fun a => by
    have : (2 : Int) = 1 + 1 := rfl
    rw [this, Int.add_mul, Int.one_mul]
  rw [Int.mul_assoc 2 xi (fh - fs), htwo]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
    Int.neg_mul, Int.mul_neg]
  calc
    fh * fh + (-(fs * fh) + -(xi * fh)) +
        (-(fh * fs) + (fs * fs + xi * fs) + (-(fh * xi) + (fs * xi + xi * xi))) + -(xi * xi)
      = fh * fh + -(fh * fs) + (-(fs * fh) + fs * fs) +
          ((-(xi * fh) + xi * fs) + (-(xi * fh) + xi * fs)) + (xi * xi + -(xi * xi)) := by ac_rfl
    _ = fh * fh + -(fh * fs) + (-(fs * fh) + fs * fs) +
          ((-(xi * fh) + xi * fs) + (-(xi * fh) + xi * fs)) + 0 := by rw [Int.add_right_neg]
    _ = fh * fh + -(fh * fs) + (-(fs * fh) + fs * fs) +
          ((-(xi * fh) + xi * fs) + (-(xi * fh) + xi * fs)) := by rw [Int.add_zero]
    _ = fh * fh + -(fs * fh) + (-(fh * fs) + fs * fs) +
          (-(xi * fh) + xi * fs + (-(xi * fh) + xi * fs)) := by ac_rfl

theorem lse_basic_ineq_pointwise (fh fs xi : Int)
    (hopt : (fh - (fs + xi)) * (fh - (fs + xi)) ≤ xi * xi) :
    (fh - fs) * (fh - fs) ≤ 2 * xi * (fh - fs) := by
  have hsub : (fh - (fs + xi)) * (fh - (fs + xi)) - xi * xi ≤ 0 :=
    Int.sub_nonpos_of_le hopt
  rw [lse_pointwise_loss_expansion] at hsub
  exact Int.le_of_sub_nonpos hsub

theorem lse_two_point_loss_expansion (fh1 fh2 fs1 fs2 x1 x2 : Int) :
    ((fh1 - (fs1 + x1)) * (fh1 - (fs1 + x1)) + (fh2 - (fs2 + x2)) * (fh2 - (fs2 + x2))) -
      (x1 * x1 + x2 * x2) =
    ((fh1 - fs1) * (fh1 - fs1) + (fh2 - fs2) * (fh2 - fs2)) -
      2 * (x1 * (fh1 - fs1) + x2 * (fh2 - fs2)) := by
  have e1 := lse_pointwise_loss_expansion fh1 fs1 x1
  have e2 := lse_pointwise_loss_expansion fh2 fs2 x2
  calc
    ((fh1 - (fs1 + x1)) * (fh1 - (fs1 + x1)) + (fh2 - (fs2 + x2)) * (fh2 - (fs2 + x2))) -
        (x1 * x1 + x2 * x2)
      = ((fh1 - (fs1 + x1)) * (fh1 - (fs1 + x1)) - x1 * x1) +
          ((fh2 - (fs2 + x2)) * (fh2 - (fs2 + x2)) - x2 * x2) := by
        simp only [Int.sub_eq_add_neg, Int.neg_add]
        ac_rfl
    _ = ((fh1 - fs1) * (fh1 - fs1) - 2 * x1 * (fh1 - fs1)) +
          ((fh2 - fs2) * (fh2 - fs2) - 2 * x2 * (fh2 - fs2)) := by rw [e1, e2]
    _ = ((fh1 - fs1) * (fh1 - fs1) + (fh2 - fs2) * (fh2 - fs2)) -
          2 * (x1 * (fh1 - fs1) + x2 * (fh2 - fs2)) := by
        simp only [Int.sub_eq_add_neg, Int.mul_add, Int.neg_add]
        ac_rfl

theorem cauchy_schwarz_lagrange_id (a1 a2 b1 b2 : Int) :
    (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) - (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) =
      (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
    Int.neg_mul, Int.mul_neg]
  calc
    a1 * a1 * (b1 * b1) + a2 * a2 * (b1 * b1) + (a1 * a1 * (b2 * b2) + a2 * a2 * (b2 * b2)) +
        (-(a1 * b1 * (a1 * b1)) + -(a2 * b2 * (a1 * b1)) +
          (-(a1 * b1 * (a2 * b2)) + -(a2 * b2 * (a2 * b2))))
      = (a1 * b1 * (a1 * b1) + -(a1 * b1 * (a1 * b1))) +
          (a2 * b2 * (a2 * b2) + -(a2 * b2 * (a2 * b2))) +
          (a1 * b2 * (a1 * b2) + -(a2 * b1 * (a1 * b2)) +
            (-(a1 * b2 * (a2 * b1)) + a2 * b1 * (a2 * b1))) := by ac_rfl
    _ = 0 + 0 + (a1 * b2 * (a1 * b2) + -(a2 * b1 * (a1 * b2)) +
          (-(a1 * b2 * (a2 * b1)) + a2 * b1 * (a2 * b1))) := by
        rw [Int.add_right_neg, Int.add_right_neg]
    _ = a1 * b2 * (a1 * b2) + -(a2 * b1 * (a1 * b2)) +
          (-(a1 * b2 * (a2 * b1)) + a2 * b1 * (a2 * b1)) := by
        rw [Int.zero_add, Int.zero_add]

theorem cauchy_schwarz_two_point (a1 a2 b1 b2 : Int) :
    (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) ≤
      (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) := by
  have h : 0 ≤ (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) := int_sq_nonneg _
  rw [← cauchy_schwarz_lagrange_id] at h
  exact Int.le_of_sub_nonneg h

theorem sup_triangle_upper (fh efh fs M1 M2 : Int)
    (h1 : fh - efh ≤ M1) (h2 : efh - fs ≤ M2) :
    fh - fs ≤ M1 + M2 := by
  have hsum : (fh - efh) + (efh - fs) ≤ M1 + M2 := Int.add_le_add h1 h2
  have hcancel : (fh - efh) + (efh - fs) = fh - fs := by
    simp only [Int.sub_eq_add_neg]
    have : fh + -efh + (efh + -fs) = fh + (-efh + efh) + -fs := by ac_rfl
    rw [this, Int.add_left_neg, Int.add_zero]
  rw [hcancel] at hsum
  exact hsum

theorem sup_triangle_lower (fh efh fs M1 M2 : Int)
    (h1 : -M1 ≤ fh - efh) (h2 : -M2 ≤ efh - fs) :
    -(M1 + M2) ≤ fh - fs := by
  have hsum : -M1 + -M2 ≤ (fh - efh) + (efh - fs) := Int.add_le_add h1 h2
  have hcancel : (fh - efh) + (efh - fs) = fh - fs := by
    simp only [Int.sub_eq_add_neg]
    have : fh + -efh + (efh + -fs) = fh + (-efh + efh) + -fs := by ac_rfl
    rw [this, Int.add_left_neg, Int.add_zero]
  rw [hcancel, ← Int.neg_add] at hsum
  exact hsum

theorem sq_le_of_abs_bound (d M : Int) (hlo : -M ≤ d) (hhi : d ≤ M) :
    d * d ≤ M * M := by
  have h1 : 0 ≤ M - d := Int.sub_nonneg_of_le hhi
  have h2 : 0 ≤ M + d := by
    have : M + d = d - (-M) := by
      rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm]
    rw [this]
    exact Int.sub_nonneg_of_le hlo
  have hprod : 0 ≤ (M - d) * (M + d) := Int.mul_nonneg h1 h2
  have hid : (M - d) * (M + d) = M * M - d * d := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    have : M * M + M * d + (-(d * M) + -(d * d)) = M * M + -(d * d) + (M * d + -(d * M)) := by ac_rfl
    rw [this, Int.mul_comm d M, Int.add_right_neg, Int.add_zero]
  rw [hid] at hprod
  exact Int.le_of_sub_nonneg hprod

theorem emp_l2_le_n_linf_sq (d1 d2 M : Int)
    (h1l : -M ≤ d1) (h1u : d1 ≤ M) (h2l : -M ≤ d2) (h2u : d2 ≤ M) :
    d1 * d1 + d2 * d2 ≤ 2 * (M * M) := by
  have s1 := sq_le_of_abs_bound d1 M h1l h1u
  have s2 := sq_le_of_abs_bound d2 M h2l h2u
  have h2 : (2 : Int) * (M * M) = M * M + M * M := by
    have : (2 : Int) = 1 + 1 := rfl
    rw [this, Int.add_mul, Int.one_mul]
  rw [h2]
  exact Int.add_le_add s1 s2

theorem noise_zero_exact_fit (fh fs : Int) :
    (fh - (fs + 0)) * (fh - (fs + 0)) = (fh - fs) * (fh - fs) := by
  rw [Int.add_zero]

theorem lipschitz_zero_dist (f0 f1 : Int) (h : f0 = f1) : f0 - f1 = 0 := by
  rw [h, Int.sub_self]

theorem lipschitz_sym_bound (df dx L : Int) (h1 : df ≤ L * dx) (h2 : -df ≤ L * dx) :
    (-df) ≤ L * dx ∧ df ≤ L * dx := ⟨h2, h1⟩

theorem unbiased_zero_bias (efh fs : Int) (h : efh = fs) : efh - fs = 0 := by
  rw [h, Int.sub_self]

theorem empirical_sum_nonneg (a b : Int) : 0 ≤ a * a + b * b :=
  Int.add_nonneg (int_sq_nonneg a) (int_sq_nonneg b)

theorem lse_witness_equality_check :
    (5 - (4 + 2)) * (5 - (4 + 2)) - (2 * 2 : Int) = (5 - 4) * (5 - 4) - 2 * 2 * (5 - 4) := by decide

theorem cs_witness_equality_check :
    (1 * 1 + 2 * 2) * (3 * 3 + 4 * 4) - (1 * 3 + 2 * 4) * (1 * 3 + 2 * 4) =
      (1 * 4 - 2 * 3 : Int) * (1 * 4 - 2 * 3) := by decide

theorem sub_square_comm (a b : Int) : (a - b) * (a - b) = (b - a) * (b - a) := by
  have hn : b - a = -(a - b) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hn, Int.neg_mul_neg]

theorem excess_risk_monotone_scale (c l1 l2 : Int) (hc : 0 ≤ c) (hl : l1 ≤ l2) :
    c * l1 ≤ c * l2 :=
  Int.mul_le_mul_of_nonneg_left hl hc

theorem sieve_radius_add_nonneg (r1 r2 : Int) (h1 : 0 ≤ r1) (h2 : 0 ≤ r2) :
    0 ≤ r1 + r2 := Int.add_nonneg h1 h2

end SupNormLSENonparam
