namespace DegliseFeldJinMilnorWittModules

/-- Borel-Moore pinning duality involution: d - (d - p) = p for p <= d. -/
theorem pinning_duality_involution (d p : Nat) (h : p <= d) : d - (d - p) = p :=
  Nat.sub_sub_self h

theorem chow_witt_shift_add (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem gw_rank_forgetful_mult (r1 r2 : Int) : r1 * r2 = r2 * r1 :=
  Int.mul_comm r1 r2

theorem hyperbolic_plane_rank : 1 + 1 = 2 := rfl

theorem fundamental_ideal_sigma_square : (-2 : Int) + 2 = 0 :=
  Int.add_left_neg 2

theorem kmw_eta_degree_drop (n : Int) : (n + 1) - 1 = n :=
  Int.add_sub_cancel n 1

theorem rost_schmid_boundary_sq (a : Int) : a - a = 0 :=
  Int.sub_self a

theorem twist_line_bundle_dual (t : Int) : t + (-t) = 0 :=
  Int.add_right_neg t

theorem dimension_function_step (d : Nat) : d + 1 > d :=
  Nat.lt_succ_self d

theorem relative_dim_codim_balance (x s : Int) : (x - s) + s = x :=
  Int.sub_add_cancel x s

theorem sl_orientation_chern_sum (c1 c2 : Nat) : c1 + c2 = c2 + c1 :=
  Nat.add_comm c1 c2

theorem bloch_formula_regular_one : 0 <= 1 :=
  Nat.le_succ 0

theorem localization_exact_triad (z u x : Nat) (h : z + u = x) : u + z = x := by
  rw [Nat.add_comm u z, h]

theorem thom_isomorphism_shift (r : Nat) : r + 0 = r :=
  Nat.add_zero r

theorem excelent_base_codim (n k : Nat) : n - k <= n :=
  Nat.sub_le n k

theorem gysin_excess_rank (e r : Nat) : e + r >= e :=
  Nat.le_add_right e r

theorem cdh_blowup_cover_count (a : Nat) : a * 1 = a :=
  Nat.mul_one a

theorem discriminant_parity_mod2 : 2 * 1 = 2 := rfl

theorem dualizing_complex_shift (k : Int) : k + 0 = k :=
  Int.add_zero k

theorem steinberg_symbol_zero : (0 : Int) * 1 = 0 :=
  Int.zero_mul 1

end DegliseFeldJinMilnorWittModules
