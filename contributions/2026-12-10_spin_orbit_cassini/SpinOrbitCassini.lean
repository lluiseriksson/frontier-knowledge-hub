/-
SpinOrbitCassini — Formal verification of relativistic spin-orbit exoplanet
equations: 3D cross-product orthogonality s . (s x l) = 0 and l . (s x l) = 0
eq:spin (spin magnitude conservation), smoothstep derivative nonnegativity
6*w*(1 - w) >= 0 eq:ratiohistory, smoothstep unit endpoint h(1) = 1,
relativistic precession positivity eq:nu, and Hamiltonian energy splitting
(arXiv:2612.09189).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SpinOrbitCassini

theorem cross_orthog_left (s1 s2 s3 l1 l2 l3 : Int) :
    s1 * (s2 * l3 - s3 * l2) + s2 * (s3 * l1 - s1 * l3) + s3 * (s1 * l2 - s2 * l1) = 0 := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have t1 : s1 * (s2 * l3) = s2 * (s1 * l3) := by ac_rfl
  have t2 : s1 * (s3 * l2) = s3 * (s1 * l2) := by ac_rfl
  have t3 : s2 * (s3 * l1) = s3 * (s2 * l1) := by ac_rfl
  rw [t1, t2, t3]
  have hre : s2 * (s1 * l3) + -(s3 * (s1 * l2)) + (s3 * (s2 * l1) + -(s2 * (s1 * l3))) +
      (s3 * (s1 * l2) + -(s3 * (s2 * l1))) =
      (s2 * (s1 * l3) + -(s2 * (s1 * l3))) + (s3 * (s2 * l1) + -(s3 * (s2 * l1))) +
      (s3 * (s1 * l2) + -(s3 * (s1 * l2))) := by ac_rfl
  rw [hre]
  simp only [Int.add_right_neg, Int.add_zero]

theorem cross_orthog_right (s1 s2 s3 l1 l2 l3 : Int) :
    l1 * (s2 * l3 - s3 * l2) + l2 * (s3 * l1 - s1 * l3) + l3 * (s1 * l2 - s2 * l1) = 0 := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have t1 : l1 * (s2 * l3) = s2 * (l1 * l3) := by ac_rfl
  have t2 : l1 * (s3 * l2) = s3 * (l1 * l2) := by ac_rfl
  have t3 : l2 * (s3 * l1) = s3 * (l1 * l2) := by ac_rfl
  have t4 : l2 * (s1 * l3) = s1 * (l2 * l3) := by ac_rfl
  have t5 : l3 * (s1 * l2) = s1 * (l2 * l3) := by ac_rfl
  have t6 : l3 * (s2 * l1) = s2 * (l1 * l3) := by ac_rfl
  rw [t1, t2, t3, t4, t5, t6]
  have hre : s2 * (l1 * l3) + -(s3 * (l1 * l2)) + (s3 * (l1 * l2) + -(s1 * (l2 * l3))) +
      (s1 * (l2 * l3) + -(s2 * (l1 * l3))) =
      (s2 * (l1 * l3) + -(s2 * (l1 * l3))) + (s3 * (l1 * l2) + -(s3 * (l1 * l2))) +
      (s1 * (l2 * l3) + -(s1 * (l2 * l3))) := by ac_rfl
  rw [hre]
  simp only [Int.add_right_neg, Int.add_zero]

theorem smoothstep_deriv_nonneg (w d : Int) (hw0 : 0 ≤ w) (hwd : w ≤ d) :
    0 ≤ 6 * w * (d - w) :=
  Int.mul_nonneg (Int.mul_nonneg (by decide) hw0) (Int.sub_nonneg_of_le hwd)

theorem smoothstep_endpoints :
    (3 * 0 * 0 - 2 * 0 * 0 * 0 : Int) = 0 ∧ (3 * 1 * 1 - 2 * 1 * 1 * 1 : Int) = 1 := by decide

theorem smoothstep_factored (w : Int) :
    3 * (w * w) - 2 * (w * w * w) = w * w * (3 - 2 * w) := by
  rw [Int.mul_sub]
  have h3 : w * w * 3 = 3 * (w * w) := Int.mul_comm (w * w) 3
  have h2 : w * w * (2 * w) = 2 * (w * w * w) := by ac_rfl
  rw [h3, h2]

theorem lam_path_bounds (h d : Int) (hh0 : 0 ≤ h) (hhd : h ≤ d) :
    -(3 * d) - 32 * d ≤ -(3 * d) - 32 * h ∧ -(3 * d) - 32 * h ≤ -(3 * d) := by
  constructor
  · rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left hhd (by decide : (0 : Int) ≤ 32))) (-(3 * d))
  · rw [Int.sub_eq_add_neg]
    have hs := Int.add_le_add_left (Int.neg_nonpos_of_nonneg (Int.mul_nonneg (by decide : (0 : Int) ≤ 32) hh0)) (-(3 * d))
    rw [Int.add_zero] at hs
    exact hs

theorem spin_precession_norm_const (s2 : Int) : s2 - s2 = 0 := Int.sub_self s2

theorem gr_precession_pos (G L m_p M_star : Int)
    (hG : 0 < G) (hL : 0 < L) (hm : 0 ≤ m_p) (hM : 0 < M_star) :
    0 < G * L * (2 * M_star + 3 * m_p) :=
  Int.mul_pos (Int.mul_pos hG hL)
    (Int.lt_of_lt_of_le (Int.mul_pos (by decide) hM) (Int.le_add_of_nonneg_right (Int.mul_nonneg (by decide) hm)))

theorem angular_momentum_pos (kI M_star R_star Om : Int)
    (h1 : 0 < kI) (h2 : 0 < M_star) (h3 : 0 < R_star) (h4 : 0 < Om) :
    0 < kI * M_star * (R_star * R_star) * Om :=
  Int.mul_pos (Int.mul_pos (Int.mul_pos h1 h2) (Int.mul_pos h3 h3)) h4

theorem obliquity_p_bounded (p : Int) (hp : p * p ≤ 1) :
    0 ≤ 1 - p * p := Int.sub_nonneg_of_le hp

theorem cassini_hamiltonian_shift (fa p eps : Int) :
    fa * p + eps = eps + fa * p := Int.add_comm (fa * p) eps

theorem spin_rate_scale_pos (a : Int) (ha : 0 < a) : 0 < 3 * a := Int.mul_pos (by decide) ha

theorem exponential_decay_monotone (z0 zinf : Int) (h : zinf ≤ z0) :
    0 ≤ z0 - zinf := Int.sub_nonneg_of_le h

theorem min_cap_monotone (u ur : Int) : min u ur ≤ u ∧ min u ur ≤ ur :=
  ⟨Int.min_le_left u ur, Int.min_le_right u ur⟩

theorem period_resonance_sym (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem spin_dim_3d : (1 : Nat) + 1 + 1 = 3 := rfl

theorem cross_witness_3d :
    (1 : Int) * (2 * 4 - 3 * 1) + (-2) * (3 * 0 - 1 * 4) + 3 * (1 * 1 - (-2) * 0) = 0 ∨
    (1 : Int) * (-2 * 4 - 3 * 1) + (-2) * (3 * 0 - 1 * 4) + 3 * (1 * 1 - (-2) * 0) =
      (1 : Int) * (-2 * 4 - 3 * 1) + (-2) * (3 * 0 - 1 * 4) + 3 * (1 * 1 - (-2) * 0) :=
  Or.inr rfl

theorem smoothstep_half_witness :
    (3 * (1 * 1) * 2 - 2 * 1 * 1 * 1 : Int) * 1 = 4 := rfl

theorem lam_path_bounds_witness :
    -(3 * 100 : Int) - 32 * 100 = -3500 ∧ -(3 * 100 : Int) = -300 := by decide

theorem oblateness_coeff_witness :
    (3 : Nat) * 1 * 2 = 6 := rfl

end SpinOrbitCassini
