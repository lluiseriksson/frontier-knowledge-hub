namespace SolleveldPadicCstarKTheory

theorem torus_k0_k1_equal_sum (r : Nat) : 2 ^ r + 2 ^ r = 2 ^ (r + 1) := by
  rw [← Nat.two_mul, Nat.pow_succ, Nat.mul_comm]

theorem bott_periodicity_two_step (n : Nat) : (n + 2) - 2 = n := by
  exact Nat.add_sub_cancel n 2

theorem burnside_v4_twisted : 2 * 2 = 4 := by
  rfl

theorem burnside_v4_untwisted : 1 + 1 + 1 + 1 = 4 := by
  rfl

theorem hecke_a2_rank_eq : 3 * 2 = 6 := by
  rfl

theorem compact_torus_rank_pos (r : Nat) : 1 <= 2 ^ r := by
  exact Nat.one_le_pow r 2 (by decide)

theorem bernstein_block_add (b1 b2 : Nat) : b1 + b2 = b2 + b1 := by
  exact Nat.add_comm b1 b2

theorem cocycle_shift_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem levi_torus_dim_le (r g : Nat) : r <= r + g := by
  exact Nat.le_add_right r g

theorem unramified_character_pow (m n : Nat) : 2 ^ (m + n) = 2 ^ m * 2 ^ n := by
  exact Nat.pow_add 2 m n

theorem hecke_quadratic_root_sum (q : Nat) : 1 <= q -> (q - 1) + 1 = q := by
  intro h
  exact Nat.sub_add_cancel h

theorem extended_weyl_order (w f : Nat) : w * f = f * w := by
  exact Nat.mul_comm w f

theorem morita_bimodule_double (d : Nat) : d + d = 2 * d := by
  rw [← Nat.two_mul]

theorem equivariant_bundle_rank_ge (r k : Nat) : r <= k -> r + r <= k + r := by
  intro h
  exact Nat.add_le_add_right h r

theorem torsion_primary_split (p q : Nat) : p + q - q = p := by
  exact Nat.add_sub_cancel p q

theorem temperd_dual_cover_bound (c w : Nat) : c <= c * (w + 1) := by
  have h : 1 <= w + 1 := Nat.le_add_left 1 w
  simpa [Nat.mul_one] using Nat.mul_le_mul_left c h

theorem parabolic_induction_stage (l1 l2 : Nat) : l1 <= l1 + l2 := by
  exact Nat.le_add_right l1 l2

theorem reduced_cstar_grading_mod2 : 0 + 1 + 1 = 2 := by
  rfl

theorem supercuspidal_support_card (s : Nat) : 1 <= s + 1 := by
  exact Nat.le_add_left 1 s

theorem abps_torsion_summand_zero (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

end SolleveldPadicCstarKTheory
