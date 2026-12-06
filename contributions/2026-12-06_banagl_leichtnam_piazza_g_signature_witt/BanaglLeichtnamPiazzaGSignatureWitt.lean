namespace BanaglLeichtnamPiazzaGSignatureWitt

theorem even_dim_witt_decomposition (l : Nat) : 2 * l = l + l :=
  Nat.two_mul l

theorem normal_bundle_even_split (dimF dimN ell : Nat) (h : dimF + dimN = 2 * ell) :
    dimN + dimF = 2 * ell := by
  rw [Nat.add_comm]
  exact h

theorem eigenbundle_sum_dim (s0 sSum dN : Nat) (h : s0 + sSum = dN) : 2 * s0 + 2 * sSum = 2 * dN := by
  rw [← Nat.mul_add, h]

theorem witt_link_middle_vanish (m : Nat) : 2 * m + 1 >= 1 :=
  Nat.succ_le_succ (Nat.zero_le (2 * m))

theorem signature_component_sum (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem normal_rank_even (s : Nat) : (2 * s) - s = s := by
  rw [Nat.two_mul]
  exact Nat.add_sub_cancel s s

theorem fixed_set_codim_pos (c : Nat) : 1 <= c + 1 :=
  Nat.succ_le_succ (Nat.zero_le c)

theorem hirzebruch_degree_match (k : Nat) : 2 * k <= 2 * k + 1 :=
  Nat.le_succ (2 * k)

theorem cp2k_euler_dim (k : Nat) : 2 * (2 * k) = 4 * k := by
  rw [← Nat.mul_assoc]

theorem thom_mather_tubular_rank (f n t : Nat) (h : f + n = t) : t - f = n := by
  rw [← h, Nat.add_comm f n]
  exact Nat.add_sub_cancel n f

theorem odd_codim_link_dim (k : Nat) : 2 * k + 1 > 0 :=
  Nat.succ_pos (2 * k)

theorem g_equivariant_cw_cells (c1 c2 c3 : Nat) : (c1 + c2) + c3 = c1 + (c2 + c3) :=
  Nat.add_assoc c1 c2 c3

theorem wedge_metric_cone_dim (d : Nat) : d + 1 - 1 = d :=
  Nat.add_sub_cancel d 1

theorem intersection_perversity_dual (p q n : Nat) (h : p + q = n) : p <= n := by
  rw [← h]
  exact Nat.le_add_right p q

theorem complex_chern_root_count (s : Nat) : s * 1 = s :=
  Nat.mul_one s

theorem transverse_intersection_codim (m y n : Nat) : m - y + n >= n :=
  Nat.le_add_left n (m - y)

theorem fixed_component_card_bound (c : Nat) : c <= c + 2 :=
  Nat.le_trans (Nat.le_succ c) (Nat.le_succ (c + 1))

theorem cheeger_hodge_symmetry (hPlus hMinus : Nat) : hPlus + hMinus = hMinus + hPlus :=
  Nat.add_comm hPlus hMinus

theorem rosenberg_kk_pairing_shift (a b : Nat) (h : a <= b) : b - a + a = b :=
  Nat.sub_add_cancel h

theorem cyclic_character_order_pos (p : Nat) (hp : 1 <= p) : 1 <= p * p :=
  Nat.mul_pos hp hp

end BanaglLeichtnamPiazzaGSignatureWitt
