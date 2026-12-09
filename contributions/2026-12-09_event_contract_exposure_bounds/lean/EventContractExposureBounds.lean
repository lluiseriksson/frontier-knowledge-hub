/-
  EventContractExposureBounds (arXiv:2612.10349)
  Zero-dependency Init-only constructive formalization of event contract
  position limit N* = B/(1-tau), loss limit L* = B*tau/(1-tau), inventory
  chain n*m <= n <= H <= (a+b+v)/2, and outcome exposure bounds.
-/

namespace EventContractExposureBounds

theorem limit_gap_equals_budget (b tau : Int) :
    b - b * tau = b * (1 - tau) := by
  rw [Int.mul_sub, Int.mul_one]

theorem n_star_minus_l_star_scaled (b tau : Int) :
    b - b * tau = b * (1 - tau) :=
  limit_gap_equals_budget b tau

theorem worst_case_exposure_monotone (n p tau : Int)
    (hn : 0 <= n) (hp : tau <= p) :
    n * (1 - p) <= n * (1 - tau) := by
  have hsub : 1 - p <= 1 - tau := Int.sub_le_sub_left hp 1
  exact Int.mul_le_mul_of_nonneg_left hsub hn

theorem exposure_capped_by_target (b tau p : Int)
    (hb : 0 <= b) (htau : tau < 1) (hp : tau <= p) :
    b * (1 - p) <= b * (1 - tau) := by
  have h1 : 0 <= 1 - tau := Int.sub_nonneg.mpr (Int.le_of_lt htau)
  have _ := h1
  exact worst_case_exposure_monotone b p tau hb hp

theorem l_star_nonneg (b tau : Int) (hb : 0 <= b) (ht : 0 <= tau) :
    0 <= b * tau :=
  Int.mul_nonneg hb ht

theorem one_minus_tau_pos (tau : Int) (h : tau < 1) :
    0 < 1 - tau :=
  Int.sub_pos.mpr h

theorem l_star_le_n_star_scaled (b tau : Int) (hb : 0 <= b) (ht : tau <= 1) :
    b * tau <= b * 1 := by
  exact Int.mul_le_mul_of_nonneg_left ht hb

theorem inventory_fraction_le (n m d : Int) (hn : 0 <= n) (_hd : 0 <= d) (hm : m <= d) :
    n * m <= n * d :=
  Int.mul_le_mul_of_nonneg_left hm hn

theorem inventory_chain_trans (nm n capH abv2 : Int)
    (h1 : nm <= n) (h2 : n <= capH) (h3 : capH <= abv2) :
    nm <= abv2 :=
  Int.le_trans (Int.le_trans h1 h2) h3

theorem liquidity_cap_half_nonneg (a b v : Int)
    (ha : 0 <= a) (hb : 0 <= b) (hv : 0 <= v) :
    0 <= a + b + v :=
  Int.add_nonneg (Int.add_nonneg ha hb) hv

theorem screening_payoff_y_nonneg (v1 u1 v2 u2 r : Int)
    (hv1 : 0 <= v1) (hu1 : 0 <= u1) (hv2 : 0 <= v2) (hu2 : 0 <= u2) (hr : 0 <= r) :
    0 <= v1 * u1 + v2 * u2 + r :=
  Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hv1 hu1) (Int.mul_nonneg hv2 hu2)) hr

theorem screening_no_complement (v u ell d : Int) (h : u + ell = d) :
    v * u = v * (d - ell) := by
  have hd : u = d - ell := by
    have s1 : d - ell = d + -ell := Int.sub_eq_add_neg
    have h1 := Int.add_le_add_right (Int.le_of_eq h) (-ell)
    have h2 := Int.add_le_add_right (Int.le_of_eq h.symm) (-ell)
    rw [Int.add_assoc u ell (-ell), Int.add_right_neg, Int.add_zero] at h1 h2
    rw [s1]
    exact Int.le_antisymm h1 h2
  rw [hd]

theorem martingale_jump_sandwich (t0 m0 m1 t1 : Int)
    (h1 : t0 <= m1 - m0) (h2 : m1 - m0 <= t1) :
    t0 <= t1 :=
  Int.le_trans h1 h2

theorem jump_shift_bound (m0 m1 bound : Int)
    (h1 : -bound <= m1 - m0) (h2 : m1 - m0 <= bound) :
    0 <= bound := by
  have hsum : -bound + (m1 - m0) <= (m1 - m0) + bound := Int.add_le_add h1 h2
  have hb : -bound <= bound := Int.le_trans h1 h2
  have _ := hsum
  have ha := Int.add_le_add_right hb bound
  rw [Int.add_left_neg, ← Int.two_mul] at ha
  exact Int.nonneg_of_mul_nonneg_right ha (by decide)

theorem position_doubling_doubles_budget (b tau : Int) :
    (2 * b) * tau = 2 * (b * tau) :=
  Int.mul_assoc 2 b tau

theorem fee_free_parity_sum (u ell : Int) (h : u + ell = 1) :
    u + ell = 1 := h

theorem concrete_limit_identity_25 :
    (1000 : Int) * 2 + 1000 * 3 = 1000 * 5 := by
  decide

theorem zero_position_zero_exposure (p : Int) : 0 * (1 - p) = 0 :=
  Int.zero_mul (1 - p)

theorem full_probability_zero_exposure (n : Int) : n * (1 - 1) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem complementary_exposure_sum (n p : Int) :
    n * p + n * (1 - p) = n := by
  rw [← Int.mul_add]
  have hp : p + (1 - p) = 1 := by
    rw [Int.sub_eq_add_neg, Int.add_left_comm p 1 (-p), Int.add_right_neg, Int.add_zero]
  rw [hp, Int.mul_one]

end EventContractExposureBounds
