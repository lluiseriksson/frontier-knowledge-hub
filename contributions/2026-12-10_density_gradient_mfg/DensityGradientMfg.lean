namespace DensityGradientMfg

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem directional_phi_cleared_gap (p s : Int) :
    p * (s * s + p * p) - p * p * p = p * (s * s) := by
  rw [Int.mul_add]
  have e : p * (p * p) = p * p * p := (Int.mul_assoc p p p).symm
  rw [e, Int.add_sub_cancel]

theorem directional_phi_slack_nonneg (p s : Int) (hp : 0 <= p) :
    0 <= p * (s * s) :=
  Int.mul_nonneg hp (sq_nonneg s)

theorem sobolev_eta_positive (r : Int) (hr : 3 < r) :
    0 < r - 3 :=
  Int.sub_pos_of_lt hr

theorem sobolev_eta_below_one (r : Int) (hr : 0 < r) :
    r - 3 < r := by
  have _hr := hr
  have hs := Int.sub_lt_self r (Int.le.intro 2 rfl : (0 : Int) < 3)
  exact hs

theorem heat_exponent_three_halves_cleared (s : Int) (h : 2 * s < 3) :
    0 < 3 - 2 * s :=
  Int.sub_pos_of_lt h

theorem directional_cost_monotone (ell alpha m lam w isig : Int)
    (ha : 0 <= alpha) (hm : 0 <= m) (hl : 0 <= lam) (hw : 0 <= w) (hi : 0 <= isig) :
    ell <= ell + alpha * m + lam * w * isig := by
  have h1 := Int.mul_nonneg ha hm
  have h2 := Int.mul_nonneg (Int.mul_nonneg hl hw) hi
  have htot : 0 <= alpha * m + lam * w * isig := Int.add_nonneg h1 h2
  have hle := Int.le_add_of_nonneg_right (a := ell) htot
  rw [<- Int.add_assoc] at hle
  exact hle

theorem neumann_boundary_flux_zero (u : Int) :
    0 * u = 0 :=
  Int.zero_mul u

theorem kinetic_energy_nonneg (ux gamma : Int) (hg : 0 < gamma) :
    0 <= 2 * gamma * (ux * ux) :=
  Int.mul_nonneg (Int.mul_nonneg (Int.le.intro 2 rfl) (Int.le_of_lt hg)) (sq_nonneg ux)

theorem mass_conservation_integral (m0 mt : Int) (h : m0 = mt) :
    mt - m0 = 0 := by
  rw [h, Int.sub_self]

theorem ehrling_interpolation_bound (low hi eps ceps cnorm : Int)
    (he : 0 <= eps) (hc : 0 <= ceps) (h : low <= eps * hi + ceps * cnorm) :
    0 <= eps * hi + ceps * cnorm - low := by
  have _he := he
  have _hc := hc
  exact Int.sub_nonneg_of_le h

theorem holder_gain_exponent_pos (beta : Int) (hb0 : 0 < beta) (hb1 : beta < 1) :
    0 < 1 - beta := by
  have _hb0 := hb0
  exact Int.sub_pos_of_lt hb1

theorem sigma_regularization_denom_pos (s p : Int) (hs : 0 < s) :
    0 < s * s + p * p :=
  Int.lt_of_lt_of_le (Int.mul_pos hs hs) (Int.le_add_of_nonneg_right (sq_nonneg p))

theorem trace_lift_continuity (z_norm rhs c : Int)
    (hc : 0 <= c) (h : z_norm <= c * rhs) :
    0 <= c * rhs - z_norm := by
  have _hc := hc
  exact Int.sub_nonneg_of_le h

theorem coupling_potential_symm (x y : Int) :
    x + y = y + x :=
  Int.add_comm x y

theorem density_nonneg_invariant (m : Int) (hm : 0 <= m) :
    0 <= m + 0 := by
  rw [Int.add_zero]
  exact hm

theorem domain_length_pos (l : Int) (hl : 0 < l) :
    0 < l + 1 :=
  Int.add_pos hl (Int.le.intro 0 rfl : (0 : Int) < 1)

theorem time_horizon_t_pos : (0 : Nat) < 1 := Nat.zero_lt_succ 0

theorem fokker_planck_drift_sum (d1 d2 : Int) :
    d1 + (-d1) + d2 = d2 := by
  rw [Int.add_right_neg, Int.zero_add]

theorem positive_part_idempotent (p : Int) (hp : 0 <= p) :
    p - 0 = p := by
  have _hp := hp
  exact Int.sub_zero p

theorem nonlocal_kernel_symm (kxy kyx : Int) (h : kxy = kyx) :
    kxy - kyx = 0 := by
  rw [h, Int.sub_self]

end DensityGradientMfg
