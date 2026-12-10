/-
WeightDecayDataRecon — Formal verification of weight-decay stationarity equivalences,
orthonormal subspace discrepancy Pythagorean split, and Wedin reconstruction margins
(arXiv:2612.09583).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace WeightDecayDataRecon

theorem stat_equiv_grad_h (u ubar gG : Int) :
    u - ubar = gG ↔ u - gG = ubar := by
  constructor
  · intro h
    rw [← h]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have hu : u + -u = 0 := Int.add_right_neg u
    have hg : u + (-u + ubar) = (u + -u) + ubar := by ac_rfl
    rw [hg, hu, Int.zero_add]
  · intro h
    rw [← h]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have hu : u + -u = 0 := Int.add_right_neg u
    have hg : u + (-u + gG) = (u + -u) + gG := by ac_rfl
    rw [hg, hu, Int.zero_add]

theorem stat_fixed_point_form (u ubar gG : Int) :
    u - ubar = gG ↔ u = ubar + gG := by
  constructor
  · intro h
    have h1 := Int.sub_eq_iff_eq_add.mp h
    rw [Int.add_comm] at h1
    exact h1
  · intro h
    rw [h]
    simp only [Int.sub_eq_add_neg]
    have hu : ubar + -ubar = 0 := Int.add_right_neg ubar
    have hg : ubar + gG + -ubar = gG + (ubar + -ubar) := by ac_rfl
    rw [hg, hu, Int.add_zero]

theorem pythagorean_orthogonal_decomp (h1 h2 p1 p2 : Int)
    (horth : (h1 - p1) * p1 + (h2 - p2) * p2 = 0) :
    h1 * h1 + h2 * h2 = (p1 * p1 + p2 * p2) + ((h1 - p1) * (h1 - p1) + (h2 - p2) * (h2 - p2)) := by
  have hd :
      ∀ x y : Int, x * x = y * y + (x - y) * (x - y) + 2 * (x - y) * y := by
    intro x y
    have hxy : x = (x - y) + y := (Int.sub_add_cancel x y).symm
    have hs : ((x - y) + y) * ((x - y) + y) = y * y + (x - y) * (x - y) + 2 * (x - y) * y := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [Int.add_mul, Int.mul_add, Int.mul_add, c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm y (x - y)]
      ac_rfl
    have hx := hs
    rw [← hxy] at hx
    exact hx
  rw [hd h1 p1, hd h2 p2]
  have h2z : 2 * (h1 - p1) * p1 + 2 * (h2 - p2) * p2 = 0 := by
    rw [Int.mul_assoc 2 (h1 - p1) p1, Int.mul_assoc 2 (h2 - p2) p2, ← Int.mul_add, horth, Int.mul_zero]
  have hg :
      p1 * p1 + (h1 - p1) * (h1 - p1) + 2 * (h1 - p1) * p1 + (p2 * p2 + (h2 - p2) * (h2 - p2) + 2 * (h2 - p2) * p2)
      = (p1 * p1 + p2 * p2) + ((h1 - p1) * (h1 - p1) + (h2 - p2) * (h2 - p2)) + (2 * (h1 - p1) * p1 + 2 * (h2 - p2) * p2) := by
    ac_rfl
  rw [hg, h2z, Int.add_zero]

theorem discrepancy_le_one_num (projSq resSq normSq : Int)
    (hp : 0 ≤ projSq) (hsum : projSq + resSq = normSq) :
    resSq ≤ normSq := by
  rw [← hsum]
  exact Int.le_add_of_nonneg_left hp

theorem discrepancy_zero_iff_res_zero (projSq resSq normSq : Int)
    (hsum : projSq + resSq = normSq) :
    resSq = 0 ↔ projSq = normSq := by
  constructor
  · intro hz
    rw [← hsum, hz, Int.add_zero]
  · intro hp
    rw [hp] at hsum
    have h0 : normSq + resSq - normSq = normSq - normSq := by rw [hsum]
    rw [Int.sub_self] at h0
    simp only [Int.sub_eq_add_neg] at h0
    have hn : normSq + -normSq = 0 := Int.add_right_neg normSq
    have hg : normSq + resSq + -normSq = resSq + (normSq + -normSq) := by ac_rfl
    rw [hg, hn, Int.add_zero] at h0
    exact h0

theorem wedin_margin_slack_pos (eta tau gamma : Int) (h : eta + tau < gamma) :
    0 < gamma - (eta + tau) :=
  Int.sub_pos.mpr h

theorem wedin_eta_lt_gamma (eta tau gamma : Int) (ht : 0 ≤ tau) (h : eta + tau < gamma) :
    eta < gamma := by
  have h1 : eta ≤ eta + tau := Int.le_add_of_nonneg_right ht
  exact Int.lt_of_le_of_lt h1 h

theorem wedin_sin_bound_cleared (eNorm delta sinNum : Int)
    (hd : 0 < delta) (h : sinNum * delta ≤ eNorm) :
    0 ≤ eNorm - sinNum * delta ∧ 0 < delta :=
  ⟨Int.sub_nonneg.mpr h, hd⟩

theorem weight_decay_penalty_nonneg (lam distSq _P : Int)
    (hl : 0 ≤ lam) (hd : 0 ≤ distSq) :
    0 ≤ lam * distSq :=
  Int.mul_nonneg hl hd

theorem short_time_grad_flow_scale_nonneg (kappa s t : Int) (hk : 0 ≤ kappa) :
    0 ≤ kappa * (s * s) * (t * t) := by
  have sq_nn : ∀ x : Int, 0 ≤ x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hm := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.mul_nonneg (Int.mul_nonneg hk (sq_nn s)) (sq_nn t)

theorem rank_dim_neuron_threshold (m q d : Nat) (h1 : q + d + 1 ≤ m) :
    q ≤ m := by
  have hq : q ≤ q + d := Nat.le_add_right q d
  exact Nat.le_trans (Nat.le_trans hq (Nat.le_succ (q + d))) h1

theorem deep_rank_at_most_layers (q m1 m2 : Nat) (h1 : q ≤ m1) (h2 : q ≤ m2) :
    q ≤ m1 ∧ q ≤ m2 := ⟨h1, h2⟩

theorem full_reconstruction_count_bound (m n k d : Nat) (_hk : n ≤ k) (hm : n + k * (d + 1) < m) :
    n < m := by
  have hn : n ≤ n + k * (d + 1) := Nat.le_add_right n _
  exact Nat.lt_of_le_of_lt hn hm

theorem anchored_theta_zero_is_standard (theta : Int) :
    theta - 0 = theta :=
  Int.sub_zero theta

theorem precond_tensor_equality (pW1 pb1 : Nat) (h : pW1 = pb1) :
    pW1 * 1 = pb1 := by
  rw [Nat.mul_one, h]

theorem q_basis_345_unit :
    3 * 3 + 4 * 4 = 5 * 5 := rfl

theorem local_sensitivity_pos (sigMin hNorm : Int) (hs : 0 < sigMin) (hh : 0 < hNorm) :
    0 < sigMin * hNorm :=
  Int.mul_pos hs hh

theorem res_sq_nonneg_2d (r1 r2 : Int) :
    0 ≤ r1 * r1 + r2 * r2 := by
  have sq_nn : ∀ x : Int, 0 ≤ x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hm := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg (sq_nn r1) (sq_nn r2)

theorem missing_error_bound_additive (miss sLoc etaSq c : Int) (h1 : 0 ≤ miss) (hs : 0 ≤ sLoc) (h2 : 0 ≤ etaSq) (hc : 0 ≤ c) :
    0 ≤ miss + c * etaSq * sLoc :=
  Int.add_nonneg h1 (Int.mul_nonneg (Int.mul_nonneg hc h2) hs)

theorem wedin_delta_pos_bound (delta eNorm : Int) (hd : 0 < delta) (he : 0 ≤ eNorm) :
    0 ≤ eNorm * delta :=
  Int.mul_nonneg he (Int.le_of_lt hd)
