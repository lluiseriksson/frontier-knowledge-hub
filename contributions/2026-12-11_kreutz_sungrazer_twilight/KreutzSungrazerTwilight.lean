namespace KreutzSungrazerTwilight

theorem doubling_cascade_step (n_k d_rk next_n : Nat)
    (h : next_n = n_k + 2 * d_rk) :
    n_k <= next_n := by
  subst h; exact Nat.le_add_right n_k (2 * d_rk)

theorem geometric_fragment_sum_base :
    1 + 2 + 4 + 8 + 16 = 31 := by
  decide

theorem geometric_power_recursion (p_k : Nat) :
    (p_k + 2 * p_k) = 3 * p_k := by
  calc p_k + 2 * p_k = 1 * p_k + 2 * p_k := by rw [Nat.one_mul]
    _ = (1 + 2) * p_k := (Nat.add_mul 1 2 p_k).symm

theorem ground_21c_catch_sum (headless failed : Nat) (hh : headless = 1) (hf : failed = 2) :
    headless + failed = 3 := by
  subst hh; subst hf; decide

theorem orbital_return_span (t0 tpi : Nat) (h0 : t0 = 1900) (hp : tpi = 2550) :
    tpi - t0 = 650 := by
  subst h0; subst hp; decide

theorem sub_threshold_fragment_undetected {b_frag b_thresh : Nat} (h : b_frag < b_thresh) :
    b_frag + 1 <= b_thresh :=
  h

theorem population_ii_deficit {n_ii n_i : Nat} (h : n_ii < n_i) :
    n_ii + 1 <= n_i :=
  h

theorem fragmentation_step_nonneg (t_start t_end : Nat) (_h : t_start <= t_end) :
    0 <= t_end - t_start :=
  Nat.zero_le _

theorem time_partition_exact (t0 dt nu tpi : Nat) (h : tpi = t0 + nu * dt) :
    tpi - t0 = nu * dt := by
  subst h; exact Nat.add_sub_cancel_left t0 (nu * dt)

theorem cascade_mass_conservation (m0 n k : Nat) (hn : n = k * m0) :
    n = k * m0 :=
  hn

theorem cubic_radius_scaling_monotone {k1 k2 : Nat} (h : k1 <= k2) :
    k1 * k1 * k1 <= k2 * k2 * k2 :=
  Nat.mul_le_mul (Nat.mul_le_mul h h) h

theorem weighted_sum_lower {r0 r1 r2 : Nat} :
    r0 <= r0 + 2 * r1 + 4 * r2 := by
  rw [Nat.add_assoc]
  exact Nat.le_add_right r0 (2 * r1 + 4 * r2)

theorem century_revisit_gap (c_next c_prev : Nat) (h1 : c_next = 26) (h2 : c_prev = 19) :
    c_next - c_prev = 7 := by
  subst h1; subst h2; decide

theorem band_brightness_dilution {l_tot n_frags : Nat} (hn : 1 <= n_frags) :
    l_tot <= l_tot * n_frags :=
  Nat.le_mul_of_pos_right l_tot hn

theorem tidal_vs_nontidal_split (n_tidal n_non tot : Nat) (h : tot = n_tidal + n_non) :
    n_non <= tot := by
  subst h; exact Nat.le_add_left n_non n_tidal

theorem exponential_decay_monotone {a1 a2 b : Nat} (h : a1 <= a2) :
    a1 * b <= a2 * b :=
  Nat.mul_le_mul_right b h

theorem survival_rate_complement (n_surv n_frag n_tot : Nat) (h : n_surv + n_frag = n_tot) :
    n_surv <= n_tot := by
  subst h; exact Nat.le_add_right n_surv n_frag

theorem perihelion_distance_positive (q_peri : Nat) (hq : 0 < q_peri) :
    1 <= q_peri :=
  hq

theorem fragment_generation_add (g1 g2 : Nat) :
    g1 + g2 = g2 + g1 :=
  Nat.add_comm g1 g2

theorem orbital_arc_scaling (a b c : Nat) :
    (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

end KreutzSungrazerTwilight
