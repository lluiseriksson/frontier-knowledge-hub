namespace NonhermitianRiccatiLyapunov

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem spectrum_outside_band_pos (z : Int) (hz : 2 < z) :
    0 < z * z - 4 := by
  have h1 : (2 : Int) * 2 < z * 2 := Int.mul_lt_mul_of_pos_right hz (Int.le.intro 1 rfl : (0 : Int) < 2)
  have h2 : z * 2 < z * z := Int.mul_lt_mul_of_pos_left hz (Int.lt_trans (Int.le.intro 1 rfl : (0 : Int) < 2) hz)
  have h4 : (4 : Int) < z * z := Int.lt_trans h1 h2
  exact Int.sub_pos_of_lt h4

theorem lyapunov_decrease_sign (e : Int) (he : 0 < e) :
    -e < 0 :=
  Int.neg_neg_of_pos he

theorem box_fourth_moment_neg_cancel : (-1 : Int) * (-1) = 1 := rfl

theorem laplace_fourth_moment_pos : (0 : Int) < 24 := Int.le.intro 23 rfl

theorem disorder_variance_nonneg (e : Int) : 0 <= e * e := sq_nonneg e

theorem fourth_power_denom_pos (z : Int) (hz : 2 < z) :
    0 < (z * z - 4) * (z * z - 4) := by
  have hd : 0 < z * z - 4 := spectrum_outside_band_pos z hz
  exact Int.mul_pos hd hd

theorem localization_length_inverse_gap (g0 g1 : Int) (h : g1 < g0) :
    0 < g0 - g1 :=
  Int.sub_pos_of_lt h

theorem hopping_symmetry_pair : (1 : Int) + 1 = 2 := rfl

theorem lattice_chain_length_pos (l : Nat) : 0 < l + 1 := Nat.zero_lt_succ l

theorem transfer_step_monotone (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem riccati_shift_identity (z eps s : Int) :
    (z - eps - s) + s = z - eps :=
  Int.sub_add_cancel (z - eps) s

theorem eigen_density_nonneg (n a : Int) (hn : 0 <= n) (ha : 0 <= a) :
    0 <= n * a :=
  Int.mul_nonneg hn ha

theorem clean_limit_zero_disorder (w : Int) (hw : w = 0) :
    w * w = 0 := by
  rw [hw, Int.zero_mul]

theorem weak_coupling_order_two (w : Int) :
    0 <= w * w :=
  sq_nonneg w

theorem balanced_moment_sum_comm (m2 m4 : Int) :
    m2 + m4 = m4 + m2 :=
  Int.add_comm m2 m4

theorem complex_energy_norm_nonneg (x y : Int) :
    0 <= x * x + y * y :=
  Int.add_nonneg (sq_nonneg x) (sq_nonneg y)

theorem site_index_partition (k l : Nat) (h : k <= l) :
    (l - k) + k = l :=
  Nat.sub_add_cancel h

theorem hatano_nelson_asymmetry_zero (g : Int) :
    g + (-g) = 0 :=
  Int.add_right_neg g

theorem perturbat_expansion_assoc (g0 g2 g4 : Int) :
    (g0 + g2) + g4 = g0 + (g2 + g4) :=
  Int.add_assoc g0 g2 g4

theorem threshold_mobility_gap (e c : Int) (h : c <= e) :
    0 <= e - c :=
  Int.sub_nonneg_of_le h

end NonhermitianRiccatiLyapunov
