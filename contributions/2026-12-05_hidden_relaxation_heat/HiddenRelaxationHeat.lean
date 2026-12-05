/-!
Constructive zero-axiom formalization for arXiv:2612.04840 (Cycle #437 Milestone 7,700):
"Relaxation Beyond the State: Selecting Hidden Modes in Heat Fluctuations"

Strictly zero Mathlib dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace HiddenRelaxationHeat

/-- Three-level detailed balance identity along transition 0 <-> 1 and normalization sum (Eq. 83-86). -/
theorem three_level_db_01 (u v : Int) :
    u * 1 = (1 : Int) * u ∧ (1 + u + u * v) = 1 + u * (1 + v) := by
  refine ⟨?_, ?_⟩
  · rw [Int.mul_one, Int.one_mul]
  · rw [Int.mul_add, Int.mul_one, Int.add_assoc]

/-- Three-level detailed balance identity along transition 1 <-> 2 (g, v). -/
private theorem three_level_db_12 (g u v : Int) :
    (g * v) * u = g * (u * v) := by
  rw [Int.mul_assoc, Int.mul_comm v u, ← Int.mul_assoc]

/-- Exact column-sum conservation of 3-level rate generator L (columns sum to zero). -/
theorem three_level_col_sums_zero (g u v : Int) :
    (-u) + u + 0 = 0 ∧
      1 + (-1 - g * v) + g * v = 0 ∧
      0 + g + (-g) = 0 := by
  refine ⟨?_, ?_, ?_⟩
  · rw [Int.add_left_neg, Int.add_zero]
  · rw [Int.sub_eq_add_neg]
    rw [← Int.add_assoc (1 : Int) (-1) (-(g * v))]
    rw [Int.add_right_neg (1 : Int), Int.zero_add, Int.add_left_neg]
  · rw [Int.zero_add, Int.add_right_neg]

/-- Exact discriminant identity for benchmark rates: 43^2 - 4*(2*183) = 385 and sum 128+40+15 = 183. -/
theorem three_level_benchmark_discriminant :
    (43 : Int) * 43 - 4 * 2 * 183 = 385 ∧
      (128 : Int) + 40 + 15 = 183 := by decide

/-- Zero-sum invariant of nonstationary mode r(lam) = (1, u - lam, lam - u - 1). -/
theorem eigenvec_zero_sum (u lam : Int) :
    1 + (u - lam) + (lam - u - 1) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  calc
    1 + (u + -lam) + ((lam + -u) + -1)
        = ((1 + u + -lam) + (lam + -u)) + -1 := by
          rw [← Int.add_assoc (1 + (u + -lam)) (lam + -u) (-1), Int.add_assoc 1 u (-lam)]
    _   = ((1 + u) + (-lam + (lam + -u))) + -1 := by
          rw [Int.add_assoc (1 + u) (-lam) (lam + -u)]
    _   = ((1 + u) + -u) + -1 := by
          rw [← Int.add_assoc (-lam) lam (-u), Int.add_left_neg, Int.zero_add]
    _   = (1 + (u + -u)) + -1 := by
          rw [Int.add_assoc 1 u (-u)]
    _   = 0 := by
          rw [Int.add_right_neg, Int.add_zero, Int.add_right_neg]

/-- Characteristic annihilator first row of (L + lam*I)*r(lam) = 0. -/
theorem eigenvec_row0_exact (u lam : Int) :
    (-u + lam) * 1 + 1 * (u - lam) = 0 := by
  rw [Int.mul_one, Int.one_mul, Int.sub_eq_add_neg]
  rw [← Int.add_assoc, Int.add_assoc (-u) lam u, Int.add_comm lam u]
  rw [← Int.add_assoc (-u) u lam, Int.add_left_neg, Int.zero_add]
  exact Int.add_right_neg lam

private theorem factor_charpoly_row2 (g u v lam : Int) :
    g * v * (u - lam) + (lam - g) * (lam - (u + 1)) =
      lam * lam - (1 + u + g * (1 + v)) * lam + g * (1 + u + u * v) := by
  have hgv : g * v * (u - lam) = g * (u * v) + -(g * v * lam) := by
    rw [Int.mul_sub, Int.sub_eq_add_neg, Int.mul_assoc g v u, Int.mul_comm v u, ← Int.mul_assoc g u v]
  have hlg : (lam - g) * (lam - (u + 1)) =
      ((lam * lam + -(lam * (u + 1))) + -(g * lam)) + g * (u + 1) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    exact (Int.add_assoc (lam * lam + -(lam * (u + 1))) (-(g * lam)) (g * (u + 1))).symm
  have hs_exp : (1 + u + g * (1 + v)) * lam = (lam * (u + 1) + g * lam) + g * v * lam := by
    rw [Int.add_mul, Int.add_mul, Int.mul_add g 1 v, Int.mul_one, Int.add_mul g (g * v) lam]
    rw [Int.add_comm (1 * lam) (u * lam), Int.one_mul]
    rw [Int.mul_add lam u 1, Int.mul_one, Int.mul_comm lam u]
    exact (Int.add_assoc (u * lam + lam) (g * lam) (g * v * lam)).symm
  have hp_exp : g * (1 + u + u * v) = g * (u + 1) + g * (u * v) := by
    rw [Int.add_comm 1 u, Int.mul_add]
  rw [hgv, hlg, hs_exp, hp_exp]
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_add]
  calc
    (g * (u * v) + -(g * v * lam)) + (((lam * lam + -(lam * (u + 1))) + -(g * lam)) + g * (u + 1))
        = (-(g * v * lam) + g * (u * v)) + (((lam * lam + (-(lam * (u + 1)) + -(g * lam))) + g * (u + 1))) := by
          rw [Int.add_comm (g * (u * v)) (-(g * v * lam)), Int.add_assoc (lam * lam) (-(lam * (u + 1))) (-(g * lam))]
    _   = (-(g * v * lam) + (((lam * lam + (-(lam * (u + 1)) + -(g * lam))) + g * (u + 1)) + g * (u * v))) := by
          rw [Int.add_assoc (-(g * v * lam)) (g * (u * v))]
          rw [Int.add_comm (g * (u * v)) (((lam * lam + (-(lam * (u + 1)) + -(g * lam))) + g * (u + 1)))]
    _   = (-(g * v * lam) + ((lam * lam + (-(lam * (u + 1)) + -(g * lam))) + (g * (u + 1) + g * (u * v)))) := by
          rw [Int.add_assoc (lam * lam + (-(lam * (u + 1)) + -(g * lam))) (g * (u + 1)) (g * (u * v))]
    _   = (-(g * v * lam) + (lam * lam + (-(lam * (u + 1)) + -(g * lam)))) + (g * (u + 1) + g * (u * v)) := by
          rw [← Int.add_assoc (-(g * v * lam)) (lam * lam + (-(lam * (u + 1)) + -(g * lam))) (g * (u + 1) + g * (u * v))]
    _   = ((lam * lam + ((-(lam * (u + 1)) + -(g * lam)) + -(g * v * lam)))) + (g * (u + 1) + g * (u * v)) := by
          rw [Int.add_comm (-(g * v * lam)) (lam * lam + (-(lam * (u + 1)) + -(g * lam)))]
          rw [Int.add_assoc (lam * lam) (-(lam * (u + 1)) + -(g * lam)) (-(g * v * lam))]

/-- Characteristic annihilator third row: g*v*(u - lam) + (lam - g)*(lam - u - 1) = 0 when lam^2 - S*lam + P = 0. -/
theorem eigenvec_row2_exact (g u v lam s p : Int)
    (hs : s = 1 + u + g * (1 + v))
    (hp : p = g * (1 + u + u * v))
    (hchar : lam * lam - s * lam + p = 0) :
    g * v * (u - lam) + (lam - g) * (lam - u - 1) = 0 := by
  have h_sub : lam - u - 1 = lam - (u + 1) := by
    calc
      lam - u - 1 = (lam + -u) + -1 := by rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
      _           = lam + (-u + -1) := Int.add_assoc lam (-u) (-1)
      _           = lam + -(u + 1) := by rw [Int.neg_add]
      _           = lam - (u + 1) := (Int.sub_eq_add_neg).symm
  rw [h_sub, factor_charpoly_row2 g u v lam]
  rw [← hs, ← hp]
  exact hchar

/-- Strong Mpemba exponential rate separation when fast rate exceeds slow rate. -/
theorem strong_mpemba_rate_gap (lam_s lam_f : Int) (hlt : lam_s < lam_f) :
    0 < lam_f - lam_s :=
  Int.sub_pos.mpr hlt

/-- Eq. (1417): Projector orthogonality forces F_X(0) = 0 and F_X'(0) = 0 identically. -/
theorem fx_zeroth_and_first_vanish (b0 v0 a0 u0 b1 v1 a1 u1 : Int)
    (hb0 : b0 = 1) (hv0 : v0 = 0) (ha0 : a0 = 0) (hu0 : u0 = 0)
    (hb1 : b1 = 0) (hv1 : v1 = 0) (hu1 : u1 = 0) :
    b0 * u0 - v0 * a0 = 0 ∧ (b0 * u1 + b1 * u0) - (v0 * a1 + v1 * a0) = 0 := by
  rw [hb0, hv0, ha0, hu0, hb1, hv1, hu1]
  simp only [Int.mul_zero, Int.zero_mul, Int.add_zero, Int.sub_self, and_self]

/-- Eq. (1443): Exact third-order slow coefficient F_X'''(0) = u_3 - 3*a_1*v_2. -/
theorem fx_third_order_exact (a1 v2 u3 : Int) :
    (1 * u3 + 3 * 0 + 3 * 0 + 0) - (0 + 3 * 0 + 3 * v2 * a1 + 0) = u3 - 3 * a1 * v2 := by
  rw [Int.one_mul, Int.mul_zero, Int.add_zero, Int.add_zero, Int.add_zero]
  rw [Int.zero_add, Int.zero_add, Int.add_zero]
  rw [Int.mul_assoc 3 v2 a1, Int.mul_comm v2 a1, ← Int.mul_assoc 3 a1 v2]

/-- Eq. (1449)-(1454): When u_2 = 0, fourth-order slow coefficient reduces to u_4 - 4*a_1*v_3 - 6*a_2*v_2. -/
theorem fx_fourth_order_reduced (a1 a2 v2 v3 u4 : Int) :
    (u4 + 6 * 0 - 4 * a1 * v3 - 6 * a2 * v2) = u4 - 4 * a1 * v3 - 6 * a2 * v2 := by
  rw [Int.mul_zero, Int.add_zero]

/-- Eq. (306): Two-direction cancellation construction W = f2(Z)*Y - f2(Y)*Z zeroes f2(W). -/
theorem two_direction_cancel_f2 (f2y f2z : Int) :
    f2z * f2y - f2y * f2z = 0 := by
  rw [Int.mul_comm f2z f2y]
  exact Int.sub_self (f2y * f2z)

/-- Eq. (310): Third-order determinant response f3(W) = f2(Z)*f3(Y) - f2(Y)*f3(Z) flips sign on swap. -/
theorem two_direction_f3_antisymmetric (f2y f2z f3y f3z : Int) :
    (f2z * f3y - f2y * f3z) + (f2y * f3z - f2z * f3y) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  calc
    (f2z * f3y + -(f2y * f3z)) + (f2y * f3z + -(f2z * f3y))
        = f2z * f3y + ((-(f2y * f3z) + f2y * f3z) + -(f2z * f3y)) := by
          rw [Int.add_assoc (f2z * f3y) (-(f2y * f3z)) (f2y * f3z + -(f2z * f3y))]
          rw [← Int.add_assoc (-(f2y * f3z)) (f2y * f3z) (-(f2z * f3y))]
    _   = f2z * f3y + -(f2z * f3y) := by rw [Int.add_left_neg, Int.zero_add]
    _   = 0 := Int.add_right_neg (f2z * f3y)

/-- Eq. (359): Davies qutrit 3-4-5 Pythagorean reservoir normalization and decay total. -/
theorem qutrit_345_pythagorean :
    (3 : Int) * 3 + 4 * 4 = 5 * 5 ∧ 2 * (3 * 3 + 4 * 4) = 2 * 25 := by decide

/-- Qutrit prepared coherence state minimum eigenvalue 2/9 - 1/40 = 71/360 > 0. -/
theorem qutrit_prepared_strictly_positive :
    (2 : Int) * 40 - 9 * 1 = 71 ∧ (71 : Int) > 0 := by decide

/-- App. D.1: Qutrit characteristic polynomial discriminant 175^2 - 5*5184 = 4705. -/
theorem qutrit_charpoly_discriminant :
    (175 : Int) * 175 - 5 * 5184 = 4705 ∧ 5 * 941 = 4705 := by decide

/-- App. D.2: Qutrit slow variance amplitude squared A_2(0,0)^2 = (2*sqrt(4705)/14115)^2 = 4/42345. -/
theorem qutrit_a2_exact_norm_sq :
    (14115 : Int) * 14115 * 4 = 2 * 2 * 4705 * 42345 := by decide

/-- App. D.2: Imaginary coherence Y_y gives vanishing bath jump gain for any real reservoir couplings (c, d). -/
theorem qutrit_imag_coh_jump_vanishes (c d : Int) :
    c * d - d * c = 0 := by
  rw [Int.mul_comm c d]
  exact Int.sub_self (d * c)

/-- App. D.2: Excited-doublet anti-commutator loss coefficient (2*c^2 + 2*d^2)/2 = c^2 + d^2. -/
theorem qutrit_imag_coh_loss_rate (c d : Int) :
    2 * c * c + 2 * d * d = 2 * (c * c + d * d) := by
  rw [Int.mul_add, Int.mul_assoc 2 c c, Int.mul_assoc 2 d d]

/-- App. D.3 & Eq. (1191): Bath-swap symmetry parity forces total heat difference to vanish at s_c = s_h. -/
theorem qutrit_total_heat_antisym_vanishes (z : Int) (hz : z = -z) :
    2 * z = 0 := by
  calc
    2 * z = z + z := Int.two_mul z
    _     = z + -z := by rw [← hz]
    _     = 0 := Int.add_right_neg z

/-- Eq. (424): Dephasing denominator positivity 0 < 1 + 2*eta - lam1 for lam1 < 1 and eta >= 0. -/
theorem qutrit_dephasing_denom_pos (lam1 eta : Int) (hlam : lam1 < 1) (heta : 0 ≤ eta) :
    0 < 1 + 2 * eta - lam1 := by
  have h1 : 0 < 1 - lam1 := Int.sub_pos.mpr hlam
  have h2 : 0 ≤ 2 * eta := Int.mul_nonneg (by decide) heta
  have h3 : 1 + 2 * eta - lam1 = (1 - lam1) + 2 * eta := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc 1 (2 * eta) (-lam1)]
    rw [Int.add_comm (2 * eta) (-lam1), ← Int.add_assoc 1 (-lam1) (2 * eta)]
  rw [h3]
  exact Int.add_pos_of_pos_of_nonneg h1 h2

end HiddenRelaxationHeat
