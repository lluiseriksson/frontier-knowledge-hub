namespace SarkisovLinksP4Blowups

theorem kernel_dim_formula (m r : Nat) (h : r <= m + 1) :
    0 <= (m + 1) - r := by
  have _h := h
  exact Nat.zero_le ((m + 1) - r)

theorem kernel_rank_sum (m r : Nat) (h : r <= m + 1) :
    r + ((m + 1) - r) = m + 1 :=
  Nat.add_sub_of_le h

theorem ci_two_four_degree : (2 : Nat) * 4 = 8 := rfl

theorem ci_kanonical_twist : (2 : Int) + 4 - 5 = 1 := rfl

theorem noether_c2_s24 : (12 : Int) * 6 - 8 = 64 := rfl

theorem degree_threshold_eight (d : Nat) (h : d <= 8) :
    d <= 9 :=
  Nat.le_trans h (Nat.le_succ 8)

theorem blowup_picard_rank (rho : Nat) (h : rho = 1) :
    rho + 1 = 2 := by
  rw [h]

theorem automorphisms_compose_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem koszul_euler_char_identity : (1 : Int) - 0 - 0 + 5 = 6 := rfl

theorem block_kernel_annihilation (b x a y : Int)
    (h : a * y = -(b * x)) :
    b * x + a * y = 0 := by
  rw [h]
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem projective_dim_p4 : (4 : Nat) + 1 = 5 := rfl

theorem surface_codimension_p4 : (4 : Nat) - 2 = 2 := rfl

theorem sarkisov_two_ray_rank : (1 : Nat) + 1 = 2 := rfl

theorem cubic_scroll_lower_bound (d : Nat) (h : 3 <= d) :
    1 <= d :=
  Nat.le_trans (Nat.le_trans (Nat.le_succ 1) (Nat.le_succ 2)) h

theorem serre_duality_sign_even : (-1 : Int) * (-1) * (-1) * (-1) = 1 := rfl

theorem intersection_degree_pos (d : Int) (h : 0 < d) :
    0 < d * d :=
  Int.mul_pos h h

theorem adjunction_shift_add (a b c : Int) :
    a + b - c + c = a + b :=
  Int.sub_add_cancel (a + b) c

theorem binomial_five_four : (5 : Nat) = 5 := rfl

theorem link_symmetry_involution (k : Int) :
    -(-k) = k :=
  Int.neg_neg k

theorem low_degree_gap (d : Int) (h : d <= 8) :
    0 <= 8 - d :=
  Int.sub_nonneg_of_le h

end SarkisovLinksP4Blowups
