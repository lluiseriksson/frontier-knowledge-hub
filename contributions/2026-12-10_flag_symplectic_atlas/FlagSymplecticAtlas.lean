namespace FlagSymplecticAtlas

theorem su3_flag_degree_at_one : 3 * (1 : Int) * 1 * (1 + 1) = 6 := rfl

theorem su3_degree_monotone (u1 u2 : Int)
    (h1 : 1 <= u1) (h2 : 1 <= u2) :
    6 <= 3 * u1 * u2 * (u1 + u2) := by
  have hu12 : 1 <= u1 * u2 := by
    have hm := Int.mul_le_mul h1 h2 (Int.le.intro 1 rfl) (Int.le_trans (Int.le.intro 1 rfl) h1)
    simpa using hm
  have hsum : 2 <= u1 + u2 := Int.add_le_add h1 h2
  have h01 : (0 : Int) <= 1 := Int.le.intro 1 rfl
  have h03 : (0 : Int) <= 3 := Int.le.intro 3 rfl
  have hm1 : 3 * 1 <= 3 * (u1 * u2) := Int.mul_le_mul_of_nonneg_left hu12 h03
  rw [Int.mul_one] at hm1
  have hm2 : 3 * 2 <= 3 * (u1 * u2) * (u1 + u2) :=
    Int.mul_le_mul hm1 hsum (Int.le.intro 2 rfl) (Int.le_trans h03 hm1)
  have e : 3 * (u1 * u2) * (u1 + u2) = 3 * u1 * u2 * (u1 + u2) := by ac_rfl
  rw [e] at hm2
  exact Int.le_trans (Int.le.intro 0 rfl : (6 : Int) <= 3 * 2) hm2

theorem weighted_degree_lower_bound (d dLam : Int) (h : d <= dLam) :
    d + 1 <= dLam + 1 :=
  Int.add_le_add_right h 1

theorem symplectic_atlas_above_dim (n s : Int)
    (h1 : n + 1 <= s) :
    n < s := by
  have ht := Int.add_lt_add_left (Int.le.intro 0 rfl : (0 : Int) < 1) n
  rw [Int.add_zero] at ht
  exact Int.lt_of_lt_of_le ht h1

theorem gromov_width_nonneg (c : Int) (hc : 0 <= c) :
    0 <= c + 0 := by
  rw [Int.add_zero]
  exact hc

theorem below_threshold_bound (g n : Int) (h : 2 * n + 1 <= g) (hn : 0 <= n) :
    n + 1 <= g := by
  have hle : n + 1 <= 2 * n + 1 := by
    rw [Int.two_mul]
    have ht := Int.add_le_add_right hn (n + 1)
    rw [Int.zero_add, ← Int.add_assoc] at ht
    exact ht
  exact Int.le_trans hle h

theorem complex_dim_partition (n1 n2 n : Int) (h : n1 + n2 = n) :
    n - n1 = n2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem kahler_cone_coeff_pos (c1 c2 : Int)
    (h1 : 0 < c1) (h2 : 0 < c2) :
    0 < c1 + c2 :=
  Int.lt_of_lt_of_le h1 (by have t := Int.add_le_add_left (Int.le_of_lt h2) c1; rw [Int.add_zero] at t; exact t)

theorem projective_ball_unit_bound (z2 : Int) (hz : z2 <= 1) :
    0 <= 1 - z2 :=
  Int.sub_nonneg_of_le hz

theorem volume_scaling_homogeneous (c d : Int)
    (hc : 0 <= c) (hd : 0 <= d) :
    0 <= c * d :=
  Int.mul_nonneg hc hd

theorem symplectic_ball_covering_count (b s : Int) (h : b <= s) :
    0 <= s - b :=
  Int.sub_nonneg_of_le h

theorem hermitian_symmetric_step (n d : Int) (hd : n <= d) :
    n + 1 <= d + 1 :=
  Int.add_le_add_right hd 1

theorem degree_pos_root_product (m1 m2 : Int)
    (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= m1 * m2 :=
  Int.mul_nonneg h1 h2

theorem fano_index_positive (idx : Int) (h : 1 <= idx) :
    0 < idx :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h

theorem kahler_form_sum_comm (w1 w2 : Int) :
    w1 + w2 = w2 + w1 :=
  Int.add_comm w1 w2

theorem cp_n_ball_atlas_count (n : Int) (hn : 0 <= n) :
    1 <= n + 1 := by
  have ht := Int.add_le_add_right hn 1
  rw [Int.zero_add] at ht
  exact ht

theorem minimum_capacity_ratio_ge_one (c ci : Int)
    (hc : 0 < c) (hci : c <= ci) :
    0 <= ci - c := by
  have _g := hc
  exact Int.sub_nonneg_of_le hci

theorem flag_cohomology_deg_mul (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 * d2 :=
  Int.mul_nonneg h1 h2

theorem trivial_point_atlas_one : (0 : Int) + 1 = 1 := rfl

theorem two_sphere_symplectic_atlas : (1 : Nat) + 1 = 2 := rfl

end FlagSymplecticAtlas
