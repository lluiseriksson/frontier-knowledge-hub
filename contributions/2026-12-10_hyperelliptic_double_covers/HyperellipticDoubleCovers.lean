namespace HyperellipticDoubleCovers

theorem accola_kani_rosen_genus_cleared (g n t : Int) :
    2 * (2 * g + n - 1) = 2 * g + (n + t - 2) + (2 * g + n - t) := by
  simp only [Int.sub_eq_add_neg]
  rw [Int.two_mul (2 * g + n + -1), Int.two_mul g]
  have ea : (g + g + n + -1) + (g + g + n + -1) =
      (g + g) + (n + t + -2) + (g + g + n + -t) := by
    have e0 : g + g + n + -1 + (g + g + n + -1) + (t + -t) =
        (g + g) + (n + t + -2) + (g + g + n + -t) := by
      rw [show (-2 : Int) = -1 + -1 by rfl]
      ac_rfl
    rw [Int.add_right_neg, Int.add_zero] at e0
    exact e0
  exact ea

theorem weierstrass_points_count_even (g : Nat) :
    (2 * g + 2) % 2 = 0 := by
  rw [← Nat.mul_one 2, ← Nat.mul_add, Nat.mul_comm]
  exact Nat.mul_mod_left (g + 1) 2

theorem genus_cover_positive (g n : Int) (hg : 2 <= g) (hn : 1 <= n) :
    4 <= 2 * g + n - 1 := by
  have h1 : 4 <= 2 * g := Int.mul_le_mul_of_nonneg_left hg (Int.le.intro 2 rfl)
  have h2 : 0 <= n - 1 := Int.sub_nonneg_of_le hn
  have hs := Int.add_le_add h1 h2
  rw [Int.add_zero, ← Int.add_sub_assoc] at hs
  exact hs

theorem branch_divisor_degree_even (n : Nat) :
    (2 * n) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left n 2

theorem fixed_point_partition_sum (w t : Int) (h : t <= w) :
    (w - t) + t = w := by
  have _g := h
  exact Int.sub_add_cancel w t

theorem genus_two_compatible_ten : (20 : Nat) / 2 = 10 := rfl

theorem klein_moduli_group_72 : (6 : Nat) * 6 * 2 = 72 := rfl

theorem m07_moduli_dimension_four : (7 : Nat) - 3 = 4 := rfl

theorem hyperelliptic_g_ge_two (g : Int) (hg : 2 <= g) :
    6 <= 2 * g + 2 := by
  have hm := Int.mul_le_mul_of_nonneg_left hg (Int.le.intro 2 rfl : (0 : Int) <= 2)
  exact Int.add_le_add_right hm 2

theorem quotient_sigma_nonneg (n t : Int) (h : 2 <= n + t) :
    0 <= n + t - 2 :=
  Int.sub_nonneg_of_le h

theorem quotient_tausigma_nonneg (g n t : Int)
    (hg : 0 <= g) (ht : t <= n) :
    0 <= 2 * g + (n - t) :=
  Int.add_nonneg (Int.mul_nonneg (Int.le.intro 2 rfl) hg) (Int.sub_nonneg_of_le ht)

theorem tower_middle_degree_binom : (6 : Nat) * 5 * 4 / 6 = 20 := rfl

theorem deck_involution_order_two (k : Nat) :
    2 * k = k + k :=
  Nat.two_mul k

theorem prym_complement_nonneg (gc g : Int) (h : g <= gc) :
    0 <= gc - g :=
  Int.sub_nonneg_of_le h

theorem ramification_t_bound (t w : Int) (h : t <= w) :
    0 <= w - t :=
  Int.sub_nonneg_of_le h

theorem unramified_n_ge_one (n : Int) (hn : 1 <= n) :
    0 < n :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hn

theorem parity_n_minus_t_even (k : Nat) :
    (2 * k) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left k 2

theorem connected_cover_genus_step (g : Int) (hg : 2 <= g) :
    0 < g :=
  Int.lt_of_lt_of_le (Int.le.intro 1 rfl) hg

theorem zero_ramification_trivial : (0 : Nat) + 4 = 4 := rfl

theorem klein_quotient_deg_seven : (7 : Nat) - 1 = 6 := rfl

end HyperellipticDoubleCovers
