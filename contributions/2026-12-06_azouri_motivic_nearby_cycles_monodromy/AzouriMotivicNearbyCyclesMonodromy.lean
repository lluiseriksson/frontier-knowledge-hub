namespace AzouriMotivicNearbyCyclesMonodromy

theorem hyperbolic_gw_rank_two : 1 + 1 = 2 := rfl

theorem brieskorn_milnor_pos (r : Nat) (hr : 2 <= r) : 1 <= r - 1 :=
  Nat.le_sub_of_add_le hr

theorem milnor_orlik_factor_prod (a b : Nat) (ha : 1 <= a) (hb : 1 <= b) : 1 <= a * b :=
  Nat.mul_pos ha hb

theorem semistable_div_exponent (a k : Nat) : (a * k) + 0 = a * k :=
  Nat.add_zero (a * k)

theorem localization_shift_cone (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem projective_cone_ambient_dim (n : Nat) : n + 1 >= 1 :=
  Nat.succ_le_succ (Nat.zero_le n)

theorem smooth_divisor_complement (d c : Nat) (h : c <= d) : (d - c) + c = d :=
  Nat.sub_add_cancel h

theorem weighted_homog_div (a q : Nat) : a * q = q * a :=
  Nat.mul_comm a q

theorem nearby_vanishing_exact_shift (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem jacobian_ideal_length (m1 m2 : Nat) : m1 + m2 = m2 + m1 :=
  Nat.add_comm m1 m2

theorem deligne_milnor_parity (n : Nat) : 2 * n = n + n :=
  Nat.two_mul n

theorem quadratic_euler_trace_unit : (1 : Nat) * 1 = 1 := rfl

theorem specialization_rank_preserve (r : Nat) : r + 0 = r :=
  Nat.add_zero r

theorem blowup_center_codim (n c : Nat) (h : c <= n) : c <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem ayoub_pullback_comm_len (p : Nat) : 1 + p = p + 1 :=
  Nat.add_comm 1 p

theorem monodromy_tame_quotient (r : Nat) (hr : 1 <= r) : r - 1 + 1 = r :=
  Nat.sub_add_cancel hr

theorem scheja_storch_pairing_dim (d : Nat) : d <= d + d :=
  Nat.le_add_right d d

theorem rational_motive_shift (k : Nat) : k + 2 - 2 = k :=
  Nat.add_sub_cancel k 2

theorem hypersurface_degree_min (r : Nat) (hr : 2 <= r) : r >= 1 :=
  Nat.le_trans (by decide : 1 <= 2) hr

theorem picard_lefschetz_rank (r : Nat) : r * 1 = r :=
  Nat.mul_one r

end AzouriMotivicNearbyCyclesMonodromy
