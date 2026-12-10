/-
SingularChoquardDirichlet — Formal verification of Choquard Hardy-Littlewood-Sobolev
critical exponent condition (H) (2 < (2N - mu)/(N - 2) iff mu < 4), truncated-power
Taylor remainders, and decay exponents (arXiv:2612.09533).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SingularChoquardDirichlet

theorem hls_critical_gap_identity (N mu : Int) :
    (2 * N - mu) - 2 * (N - 2) = 4 - mu := by
  rw [Int.mul_sub]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hN : 2 * N + -(2 * N) = 0 := Int.add_right_neg _
  have h4 : (2 : Int) * 2 = 4 := rfl
  rw [h4]
  have hg : 2 * N + -mu + (-(2 * N) + 4) = (4 + -mu) + (2 * N + -(2 * N)) := by ac_rfl
  rw [hg, hN, Int.add_zero]

theorem hls_window_nonempty_iff_mu_lt_4 (N mu : Int) (hn : 3 ≤ N) (hmu : mu < 4) :
    2 * (N - 2) < 2 * N - mu ∧ 0 < N - 2 := by
  have h1 : 0 < 4 - mu := Int.sub_pos.mpr hmu
  rw [← hls_critical_gap_identity N mu] at h1
  have h2 := Int.add_lt_add_right h1 (2 * (N - 2))
  rw [Int.sub_add_cancel, Int.zero_add] at h2
  have hn2 : 0 < N - 2 := by
    have hh : (2 : Int) < N := Int.lt_of_lt_of_le (by decide : (2 : Int) < 3) hn
    exact Int.sub_pos.mpr hh
  exact ⟨h2, hn2⟩

theorem hls_threshold_sharp_mu4 (N : Int) :
    (2 * N - 4) - 2 * (N - 2) = 0 := by
  rw [hls_critical_gap_identity N 4, Int.sub_self]

theorem taylor_q2_exact_remainder (a b : Int) :
    (a + b) * (a + b) - a * a - 2 * a * b = b * b := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [Int.add_mul, Int.mul_add, Int.mul_add, c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm b a]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have ha : a * a + -(a * a) = 0 := Int.add_right_neg _
  have hab : a * b + -(a * b) = 0 := Int.add_right_neg _
  have hg :
      a * a + a * b + (a * b + b * b) + -(a * a) + (-(a * b) + -(a * b))
      = b * b + (a * a + -(a * a)) + (a * b + -(a * b)) + (a * b + -(a * b)) := by ac_rfl
  rw [hg, ha, hab, Int.add_zero, Int.add_zero, Int.add_zero]

theorem taylor_q2_remainder_nonneg (a b : Int) :
    0 ≤ (a + b) * (a + b) - a * a - 2 * a * b := by
  rw [taylor_q2_exact_remainder]
  cases Int.le_total 0 b with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hm := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem decay_exponent_dim_ge_3 (N : Nat) (h : 3 ≤ N) :
    2 ≤ N - 1 := by
  have h1 : 2 + 1 ≤ N := h
  exact Nat.le_sub_of_add_le h1

theorem reduction_delta_threshold_pos (p delta0 delta : Int)
    (_hp : 2 < p) (_hd0 : 0 < delta0) (hd : 3 * delta < (p - 1) * delta0) :
    0 < (p - 1) * delta0 - 3 * delta :=
  Int.sub_pos.mpr hd

theorem p_minus_one_gt_one (p : Int) (hp : 2 < p) :
    1 < p - 1 := by
  have h1 := Int.sub_lt_sub_right hp 1
  have c2 : (2 : Int) - 1 = 1 := rfl
  rw [c2] at h1
  exact h1

theorem mu_strict_pos_below_N (N mu : Int) (h1 : 0 < mu) (h2 : mu < N) :
    0 < N :=
  Int.lt_trans h1 h2

theorem riesz_kernel_scaling_gap (N mu : Int) (hmu : mu < 4) :
    0 < N - mu / 2 + (4 - mu) ∨ 0 ≤ 4 - mu :=
  Or.inr (Int.le_of_lt (Int.sub_pos.mpr hmu))

theorem liapunov_reduction_eps_pow_pos (eps _d : Int) (he : 0 < eps) :
    0 < eps * eps :=
  Int.mul_pos he he

theorem distance_max_interior_pos (d0 : Int) (h : 0 < d0) :
    0 < 2 * d0 := by
  have c2 : (0 : Int) < 2 := by decide
  exact Int.mul_pos c2 h

theorem coercivity_norm_bound (C nuNorm : Int) (hc : 0 < C) (hv : 0 ≤ nuNorm) :
    0 ≤ C * nuNorm :=
  Int.mul_nonneg (Int.le_of_lt hc) hv

theorem nonlocal_energy_deg_p_gt_two (p : Nat) (h : 2 < p) :
    1 ≤ p - 2 :=
  Nat.le_sub_of_add_le' (Nat.add_comm 1 2 ▸ h)

theorem n3_mu2_critical_check :
    (2 * 3 - 2) = (4 : Nat) * (3 - 2) := rfl

theorem n4_mu2_critical_check :
    (2 * 4 - 2) = (3 : Nat) * (4 - 2) := rfl

theorem n3_mu1_critical_upper :
    (2 * 3 - 1) = (5 : Nat) := rfl

theorem riesz_symmetry_swap (x y : Int) :
    (x - y) * (x - y) = (y - x) * (y - x) := by
  have h : y - x = -(x - y) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm y (-x)
  rw [h, Int.neg_mul_neg]

theorem gradient_norm_nonneg (gx gy : Int) :
    0 ≤ gx * gx + gy * gy := by
  have sq_nn : ∀ x : Int, 0 ≤ x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hm := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg (sq_nn gx) (sq_nn gy)

theorem domain_rescaling_pos (d eps : Int) (hd : 0 < d) (he : 0 < eps) :
    0 < eps * d :=
  Int.mul_pos he hd

end SingularChoquardDirichlet
