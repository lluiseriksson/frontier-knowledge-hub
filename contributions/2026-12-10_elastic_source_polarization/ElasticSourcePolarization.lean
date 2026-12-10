namespace ElasticSourcePolarization

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem sampling_bilinear_transpose (p1 p2 g11 g12 g21 g22 q1 q2 : Int) :
    p1 * (g11 * q1 + g12 * q2) + p2 * (g21 * q1 + g22 * q2) =
    (g11 * p1 + g21 * p2) * q1 + (g12 * p1 + g22 * p2) * q2 := by
  simp only [Int.mul_add, Int.add_mul]
  ac_rfl

theorem p_s_wave_orthogonal (gx gy : Int) :
    gx * (-gy) + gy * gx = 0 := by
  rw [Int.mul_neg, Int.mul_comm gx gy, Int.add_left_neg]

theorem symmetric_block_spd_2x2 (x1 x2 : Int) :
    0 <= 3 * (x1 * x1) + (x1 + x2) * (x1 + x2) + 3 * (x2 * x2) :=
  Int.add_nonneg
    (Int.add_nonneg (Int.mul_nonneg (Int.le.intro 3 rfl) (sq_nonneg x1)) (sq_nonneg (x1 + x2)))
    (Int.mul_nonneg (Int.le.intro 3 rfl) (sq_nonneg x2))

theorem sylvester_minor_2x2_pos (a b c : Int) (h : b * b < a * c) :
    0 < a * c - b * b :=
  Int.sub_pos_of_lt h

theorem navier_lame_modulus_pos (mu lam : Int)
    (hm : 0 < mu) (hl : 0 <= lam) :
    0 < 2 * mu + lam := by
  have hm2 : 0 < 2 * mu := Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hm
  exact Int.lt_of_lt_of_le hm2 (Int.le_add_of_nonneg_right hl)

theorem source_superposition_add (i1 i2 : Int) :
    i1 + i2 = i2 + i1 :=
  Int.add_comm i1 i2

theorem polarization_dominance_gap (p1 p2 c : Int) (h : p2 * p2 < c * (p1 * p1)) :
    0 < c * (p1 * p1) - p2 * p2 :=
  Int.sub_pos_of_lt h

theorem wave_number_ratio_ordered (kp ks : Int) (h : kp < ks) :
    0 < ks - kp :=
  Int.sub_pos_of_lt h

theorem point_source_count_pos (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem distinct_source_block_dim (m : Nat) :
    0 < 2 * m + 2 :=
  Nat.zero_lt_succ (2 * m + 1)

theorem polarization_norm_nonneg (p1 p2 : Int) :
    0 <= p1 * p1 + p2 * p2 :=
  Int.add_nonneg (sq_nonneg p1) (sq_nonneg p2)

theorem green_kernel_symmetric (g12 g21 : Int) (h : g12 = g21) :
    g12 - g21 = 0 := by
  rw [h, Int.sub_self]

theorem cauchy_stress_trace_split (s1 s2 tr : Int) (h : s1 + s2 = tr) :
    tr - s1 = s2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem far_field_radiation_residual (u iku : Int) (h : u = iku) :
    u - iku = 0 := by
  rw [h, Int.sub_self]

theorem helmholtz_mode_zero_curl (c : Int) (h : c = 0) :
    c * c = 0 := by
  rw [h, Int.zero_mul]

theorem sampling_weight_scaling (s a : Int) (hs : 0 <= s) (ha : 0 <= a) :
    0 <= s * a :=
  Int.mul_nonneg hs ha

theorem local_max_attainment (m1 m2 m : Int) (h1 : m1 <= m) (h2 : m2 <= m) :
    m1 + m2 <= m + m :=
  Int.add_le_add h1 h2

theorem frequency_omega_square_pos (om : Int) (h : 0 < om) :
    0 < om * om :=
  Int.mul_pos h h

theorem vector_dot_zero_self : (0 : Int) * 0 + 0 * 0 = 0 := rfl

theorem elastic_energy_density_nonneg (mu ep : Int) (hm : 0 <= mu) :
    0 <= mu * (ep * ep) :=
  Int.mul_nonneg hm (sq_nonneg ep)

end ElasticSourcePolarization
