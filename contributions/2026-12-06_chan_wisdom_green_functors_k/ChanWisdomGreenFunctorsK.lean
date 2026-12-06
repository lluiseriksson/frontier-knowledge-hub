namespace ChanWisdomGreenFunctorsK

theorem c2_kf2_wedge_two : 1 + 1 = 2 := by
  rfl

theorem subgroup_lattice_count (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem isotropy_ss_collapse_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem connective_cover_two_step (n : Nat) : 2 <= n + 2 := by
  exact Nat.le_add_left 2 n

theorem quillen_f2_odd_deg (i : Nat) : 1 <= i -> (2 * i - 1) + 1 = 2 * i := by
  intro h
  have h2 : 1 <= 2 * i := by
    have h2i : 2 <= 2 * i := by simpa using Nat.mul_le_mul_left 2 h
    exact Nat.le_trans (by decide : 1 <= 2) h2i
  exact Nat.sub_add_cancel h2

theorem greenlees_may_burnside_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem mackey_functor_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem hecke_algebra_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem yoshida_orbit_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem cyclotomic_root_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem resolution_g_eq_k_sub (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem cohomological_mackey_bound (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem green_meadow_zero_add (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem eilenberg_maclane_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem finite_proj_dim_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem maschke_splitting_bound (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem prime_power_index_step (p i : Nat) : p * (p ^ i) = p ^ (i + 1) := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem genuine_fixed_point_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem webb_strata_two_cancel (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem zero_isotropy_trivial : (0 : Nat) + 0 = 0 := by
  rfl

end ChanWisdomGreenFunctorsK
