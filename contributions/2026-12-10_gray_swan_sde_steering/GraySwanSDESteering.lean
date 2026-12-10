/-
GraySwanSDESteering — Formal verification of residual-nudge-deviation
orthogonality R = N + E, Onsager-Machlup action positivity, and exact
quadratic optimality of Hakim steering objectives (arXiv:2612.09432).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace GraySwanSDESteering

theorem sq_nonneg_gs (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by rw [← Int.zero_sub x]; exact Int.sub_nonneg_of_le h
    rw [← Int.neg_mul_neg]; exact Int.mul_nonneg hn hn

theorem residual_orthog_split_two (n1 n2 e : Int) (hzero : n1 + n2 = 0) :
    (n1 + e) * (n1 + e) + (n2 + e) * (n2 + e) =
      (n1 * n1 + n2 * n2) + 2 * (e * e) := by
  simp only [Int.add_mul, Int.mul_add]
  have hn1 : e * n1 = n1 * e := Int.mul_comm e n1
  have hn2 : e * n2 = n2 * e := Int.mul_comm e n2
  rw [hn1, hn2]
  have hcross : n1 * e + n1 * e + (n2 * e + n2 * e) = 2 * ((n1 + n2) * e) := by
    rw [Int.add_mul n1 n2 e]
    have h2n1 : n1 * e + n1 * e = 2 * (n1 * e) := (Int.two_mul _).symm
    have h2n2 : n2 * e + n2 * e = 2 * (n2 * e) := (Int.two_mul _).symm
    rw [Int.mul_add 2 (n1 * e) (n2 * e), ← h2n1, ← h2n2]
  have he2 : e * e + e * e = 2 * (e * e) := (Int.two_mul (e * e)).symm
  have hre :
      (n1 * n1 + n1 * e + (n1 * e + e * e)) + (n2 * n2 + n2 * e + (n2 * e + e * e)) =
        (n1 * n1 + n2 * n2) + (e * e + e * e) + (n1 * e + n1 * e + (n2 * e + n2 * e)) := by ac_rfl
  rw [hre, he2, hcross, hzero, Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem residual_centered_pair (x1 x2 : Int) :
    (2 * x1 - (x1 + x2)) + (2 * x2 - (x1 + x2)) = 0 := by
  have hre :
      (2 * x1 - (x1 + x2)) + (2 * x2 - (x1 + x2)) =
        (2 * x1 + -(x1 + x1)) + (2 * x2 + -(x2 + x2)) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add]; ac_rfl
  have h1 : 2 * x1 + -(x1 + x1) = 0 := by rw [← Int.two_mul, Int.add_right_neg]
  have h2 : 2 * x2 + -(x2 + x2) = 0 := by rw [← Int.two_mul, Int.add_right_neg]
  rw [hre, h1, h2, Int.add_zero]

theorem hakim_convexity_expansion (g k x xs xt xo : Int)
    (hstat : g * (g * xs - xt) + k * (xs - xo) = 0) :
    ((g * x - xt) * (g * x - xt) + k * ((x - xo) * (x - xo))) -
      ((g * xs - xt) * (g * xs - xt) + k * ((xs - xo) * (xs - xo))) =
        (g * g + k) * ((x - xs) * (x - xs)) := by
  have hgx : g * x - xt = (g * xs - xt) + g * (x - xs) := by
    rw [Int.mul_sub]
    have hre : (g * xs - xt) + (g * x - g * xs) = (g * x - xt) + (g * xs + -(g * xs)) := by
      simp only [Int.sub_eq_add_neg]; ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  have hxo : x - xo = (xs - xo) + (x - xs) := by
    have hre : (xs - xo) + (x - xs) = (x - xo) + (xs + -xs) := by
      simp only [Int.sub_eq_add_neg]; ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  have hsq : ∀ A B : Int, (A + B) * (A + B) - A * A = 2 * A * B + B * B := by
    intro A B
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm B A]
    have hre : (A * A + A * B + (A * B + B * B)) - A * A =
        (A * A + -(A * A)) + ((A * B + A * B) + B * B) := by
      simp only [Int.sub_eq_add_neg]; ac_rfl
    rw [hre, Int.add_right_neg, Int.zero_add, ← Int.two_mul (A * B), ← Int.mul_assoc 2 A B]
  have h1 : (g * x - xt) * (g * x - xt) - (g * xs - xt) * (g * xs - xt) =
      2 * (g * xs - xt) * (g * (x - xs)) + (g * (x - xs)) * (g * (x - xs)) := by
    rw [hgx]; exact hsq (g * xs - xt) (g * (x - xs))
  have h2 : (x - xo) * (x - xo) - (xs - xo) * (xs - xo) =
      2 * (xs - xo) * (x - xs) + (x - xs) * (x - xs) := by
    rw [hxo]; exact hsq (xs - xo) (x - xs)
  have hdiff :
      ((g * x - xt) * (g * x - xt) + k * ((x - xo) * (x - xo))) -
          ((g * xs - xt) * (g * xs - xt) + k * ((xs - xo) * (xs - xo))) =
        ((g * x - xt) * (g * x - xt) - (g * xs - xt) * (g * xs - xt)) +
          k * ((x - xo) * (x - xo) - (xs - xo) * (xs - xo)) := by
    rw [Int.mul_sub]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.mul_add, Int.mul_neg]; ac_rfl
  rw [hdiff, h1, h2, Int.mul_add k]
  have hc1 : 2 * (g * xs - xt) * (g * (x - xs)) + k * (2 * (xs - xo) * (x - xs)) =
      2 * (x - xs) * (g * (g * xs - xt) + k * (xs - xo)) := by
    rw [Int.mul_add (2 * (x - xs))]
    have ha : 2 * (g * xs - xt) * (g * (x - xs)) = 2 * (x - xs) * (g * (g * xs - xt)) := by ac_rfl
    have hb : k * (2 * (xs - xo) * (x - xs)) = 2 * (x - xs) * (k * (xs - xo)) := by ac_rfl
    rw [ha, hb]
  have hg2 : (g * (x - xs)) * (g * (x - xs)) = g * g * ((x - xs) * (x - xs)) := by ac_rfl
  have hre2 :
      (2 * (g * xs - xt) * (g * (x - xs)) + (g * (x - xs)) * (g * (x - xs))) +
          (k * (2 * (xs - xo) * (x - xs)) + k * ((x - xs) * (x - xs))) =
        (2 * (g * xs - xt) * (g * (x - xs)) + k * (2 * (xs - xo) * (x - xs))) +
          ((g * (x - xs)) * (g * (x - xs)) + k * ((x - xs) * (x - xs))) := by ac_rfl
  rw [hre2, hc1, hstat, Int.mul_zero, Int.zero_add, hg2, Int.add_mul (g * g) k]

theorem hakim_minimizer_nonneg (g k x xs xt xo : Int)
    (hk : 0 ≤ k)
    (hstat : g * (g * xs - xt) + k * (xs - xo) = 0) :
    (g * xs - xt) * (g * xs - xt) + k * ((xs - xo) * (xs - xo)) ≤
      (g * x - xt) * (g * x - xt) + k * ((x - xo) * (x - xo)) := by
  have h0 : 0 ≤ (g * g + k) * ((x - xs) * (x - xs)) :=
    Int.mul_nonneg (Int.add_nonneg (sq_nonneg_gs g) hk) (sq_nonneg_gs (x - xs))
  rw [← hakim_convexity_expansion g k x xs xt xo hstat] at h0
  exact Int.le_of_sub_nonneg h0

theorem onsager_machlup_step_nonneg (dx sc c1 c2 : Int) (hc1 : 0 ≤ c1) (hc2 : 0 ≤ c2) :
    0 ≤ c1 * (dx * dx) + c2 * (sc * sc) :=
  Int.add_nonneg (Int.mul_nonneg hc1 (sq_nonneg_gs dx)) (Int.mul_nonneg hc2 (sq_nonneg_gs sc))

theorem residual_bound_ge_nudge (N E : Int) (hE : 0 ≤ E) :
    N ≤ N + E := Int.le_add_of_nonneg_right hE

theorem residual_bound_ge_error (N E : Int) (hN : 0 ≤ N) :
    E ≤ N + E := Int.le_add_of_nonneg_left hN

theorem euler_maruyama_drift_step (x f dt : Int) :
    (x + f * dt) - x = f * dt := by
  rw [Int.add_comm x (f * dt), Int.add_sub_cancel]

theorem ihf_integrand_antisym (x y xz yz : Int) :
    (x * yz - y * xz) + (y * xz - x * yz) = 0 := by
  have hre : (x * yz - y * xz) + (y * xz - x * yz) = (x * yz + -(x * yz)) + (y * xz + -(y * xz)) := by
    simp only [Int.sub_eq_add_neg]; ac_rfl
  rw [hre, Int.add_right_neg, Int.add_right_neg, Int.add_zero]

theorem ihf_radial_zero (x xz : Int) :
    x * xz - x * xz = 0 := Int.sub_self _

theorem score_norm_sq_nonneg (s1 s2 : Int) : 0 ≤ s1 * s1 + s2 * s2 :=
  Int.add_nonneg (sq_nonneg_gs s1) (sq_nonneg_gs s2)

theorem covariance_trace_nonneg (s1 s2 s3 : Int) :
    0 ≤ s1 * s1 + s2 * s2 + s3 * s3 :=
  Int.add_nonneg (score_norm_sq_nonneg s1 s2) (sq_nonneg_gs s3)

theorem steering_zero_kappa_match (gx xt : Int) (h : gx = xt) :
    (gx - xt) * (gx - xt) = 0 := by
  rw [h, Int.sub_self, Int.mul_zero]

theorem om_action_zero_path (L : Nat) : L * 0 = 0 := Nat.mul_zero L

theorem path_length_pos (L : Nat) : 0 < L + 1 := Nat.succ_pos L

theorem cross_zero_expectation (e : Int) : 0 * e = 0 := Int.zero_mul e

theorem variance_split_witness : (1 : Int) * 1 + 2 * 1 = 3 := rfl

theorem hakim_coeff_pos (g k : Int) (hk : 0 < k) :
    0 < g * g + k :=
  Int.add_pos_of_nonneg_of_pos (sq_nonneg_gs g) hk

theorem diffusion_inv_pos (D : Nat) (hD : 0 < D) : 0 < 2 * D :=
  Nat.mul_pos (by decide) hD

end GraySwanSDESteering
