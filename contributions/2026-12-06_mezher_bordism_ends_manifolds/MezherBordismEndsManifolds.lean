namespace MezherBordismEndsManifolds

/-- 3-manifold cobordism Euler relation: 2*(k1 + 2*k0 - k0) = 2*k0 + 2*k1. -/
theorem odd_dim_bordism_boundary_euler (k0 k1 : Int) :
    2 * (k1 + 2 * k0 - k0) = 2 * k0 + 2 * k1 := by
  have h0 : k1 + 2 * k0 - k0 = k1 + k0 := by
    have h2 : 2 * k0 = k0 + k0 := by
      have ht : (2 : Int) = 1 + 1 := rfl
      rw [ht, Int.add_mul, Int.one_mul]
    rw [h2, ← Int.add_assoc k1 k0 k0, Int.add_sub_cancel]
  rw [h0, Int.mul_add, Int.add_comm (2 * k1) (2 * k0)]

theorem boundary_manifold_codim (d : Nat) (h : d >= 1) : (d - 1) + 1 = d :=
  Nat.sub_add_cancel h

theorem surface_gluing_euler_add (c0 w : Int) : (c0 + w) - w = c0 :=
  Int.add_sub_cancel c0 w

theorem sequential_colimit_index_step (i : Nat) : i < i + 1 :=
  Nat.lt_succ_self i

theorem representable_collar_euler_zero (c : Int) : c + 0 = c :=
  Int.add_zero c

theorem cospan_pushout_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem exhaustion_interior_mono (i j : Nat) (h : i <= j) : i + 1 <= j + 1 :=
  Nat.succ_le_succ h

theorem diff_c_fiber_inclusion : (1 : Nat) <= 1 + 0 := by
  rw [Nat.add_zero]
  exact Nat.le_refl 1

theorem invertible_bordism_dim_eq (d : Nat) : d = d := rfl

theorem pro_system_cofinal_step (k : Nat) : 2 * k >= k := by
  have h2 : 2 * k = k + k := by rw [Nat.succ_mul, Nat.one_mul]
  rw [h2]
  exact Nat.le_add_right k k

theorem empty_initial_slice_zero : (0 : Nat) + 0 = 0 := rfl

theorem compact_exhaustion_union_step (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem weiss_good_cofunctor_dim (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem morse_index_upper (k d : Nat) (h : k <= d) : k <= d + 1 :=
  Nat.le_trans h (Nat.le_succ d)

theorem manifold_interior_dim_preserve (d : Nat) : d * 1 = d :=
  Nat.mul_one d

theorem gluing_boundary_cancellation (b : Int) : b - b = 0 :=
  Int.sub_self b

theorem sequential_yoneda_shift (n m : Nat) : n + m >= m :=
  Nat.le_add_left m n

theorem isotopy_invertible_diff (x y : Int) : x + (-x) + y = y := by
  rw [Int.add_right_neg x, Int.zero_add]

theorem cylinder_h_cobordism_rank : 1 + 0 = 1 := rfl

theorem handles_glued_surface_euler (g : Nat) : 2 * (g + 1) = 2 * g + 2 :=
  Nat.mul_add 2 g 1

end MezherBordismEndsManifolds
