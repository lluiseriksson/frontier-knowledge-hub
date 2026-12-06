namespace DavisFlatConnectionsClassicalLieGroups

/-- Orthogonal / Spin homotopy bound stability ceiling m <= n - d - 2 implies m + d + 2 <= n. -/
theorem orth_range_to_rank (m n d : Nat) (h : m + d + 2 <= n) : n >= d + 2 := by
  rw [Nat.add_assoc m d 2] at h
  exact Nat.le_trans (Nat.le_add_left (d + 2) m) h

theorem unitary_range_double (n d m : Nat) (h : m <= 2 * n - d - 1) : m <= 2 * n :=
  Nat.le_trans h (Nat.le_trans (Nat.sub_le (2 * n - d) 1) (Nat.sub_le (2 * n) d))

theorem unitary_vs_su_betti_gap (u su b3 : Nat) (h : u = su + b3) : u >= su := by
  rw [h]
  exact Nat.le_add_right su b3

theorem orth_degree_step (m i : Nat) : 3 * m + 4 * (i + 1) + 1 = (3 * m + 4 * i + 1) + 4 := by
  rw [Nat.mul_add 4 i 1, Nat.mul_one]
  rw [← Nat.add_assoc (3 * m) (4 * i) 4, Nat.add_assoc (3 * m + 4 * i) 4 1,
      Nat.add_comm 4 1, ← Nat.add_assoc (3 * m + 4 * i) 1 4]

theorem unitary_degree_step (m i : Nat) : m + 2 * (i + 1) + 1 = (m + 2 * i + 1) + 2 := by
  rw [Nat.mul_add 2 i 1, Nat.mul_one]
  rw [← Nat.add_assoc m (2 * i) 2, Nat.add_assoc (m + 2 * i) 2 1,
      Nat.add_comm 2 1, ← Nat.add_assoc (m + 2 * i) 1 2]

theorem orth_pi0_first_degree : 3 * 0 + 4 * 1 + 1 = 5 := rfl

theorem su_pi0_first_degree : 0 + 2 * 2 + 1 = 5 := rfl

theorem u_pi0_first_degree : 0 + 2 * 1 + 1 = 3 := rfl

theorem chern_weil_cutoff_even (m i : Nat) : 2 * m + 2 * i = 2 * (m + i) :=
  (Nat.mul_add 2 m i).symm

theorem chern_weil_exceeds_dim (m i : Nat) (h : i >= 1) : 2 * m + 2 * i > m := by
  have hi : 2 * i >= 2 := by
    have h1 : 2 * 1 = 2 := rfl
    rw [← h1]
    exact Nat.mul_le_mul_left 2 h
  have h2m : 2 * m >= m := by
    have hs : 2 * m = m + m := by rw [Nat.succ_mul, Nat.one_mul]
    rw [hs]
    exact Nat.le_add_right m m
  have hsum : 2 * m + 2 * i >= m + 2 := Nat.add_le_add h2m hi
  exact Nat.lt_of_lt_of_le (Nat.lt_of_lt_of_le (Nat.lt_succ_self m) (Nat.le_succ (m + 1))) hsum

theorem poincare_duality_betti_sym (b d k : Nat) (h : k <= d) : b + (d - k + k) = b + d := by
  rw [Nat.sub_add_cancel h]

theorem torus_euler_pair_zero (n : Nat) : Int.ofNat n - Int.ofNat n = 0 :=
  Int.sub_self (Int.ofNat n)

theorem rank_lower_bound_monotone (a b c : Nat) (h : a <= b) : a + c <= b + c :=
  Nat.add_le_add_right h c

theorem product_manifold_dim (d1 d2 : Nat) : d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem spin_double_cover_dim (n : Nat) : n * (n - 1) + 0 = n * (n - 1) :=
  Nat.add_zero (n * (n - 1))

theorem su_vs_u_range_equal (n d : Nat) : 2 * n - d - 1 = 2 * n - (d + 1) :=
  Nat.sub_sub (2 * n) d 1

theorem baird_ramras_m_bound (m : Nat) : 3 * m + 5 >= m + 5 :=
  Nat.add_le_add_right (by
    have h3 : 3 * m = m + m + m := by
      rw [Nat.succ_mul, Nat.succ_mul, Nat.one_mul]
    rw [h3, Nat.add_assoc m m m]
    exact Nat.le_add_right m (m + m)) 5

theorem betti_nonneg_sum (s x : Nat) : s + x >= s :=
  Nat.le_add_right s x

theorem holonomy_fiber_dim_shift (m : Nat) : (m + 2) + 1 = m + 3 :=
  Nat.add_assoc m 2 1

theorem universal_cover_deck_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

end DavisFlatConnectionsClassicalLieGroups
