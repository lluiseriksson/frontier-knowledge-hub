namespace BooleanPolyClosureDotDepth

theorem word_concat_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem idempotent_power_step (n : Nat) :
    n + 1 >= 1 :=
  Nat.succ_le_succ (Nat.zero_le n)

theorem omega_power_stabilize (k : Nat) :
    k <= k + k :=
  Nat.le_add_right k k

theorem band_monoid_length_zero : (0 : Nat) + 0 = 0 := rfl

theorem green_j_order_trans (a b c : Nat) (h1 : a <= b) (h2 : b <= c) :
    a <= c :=
  Nat.le_trans h1 h2

theorem green_h_antisymm (a b : Nat) (h1 : a <= b) (h2 : b <= a) :
    a = b :=
  Nat.le_antisymm h1 h2

theorem swap_arity_six : (1 : Nat) + 1 + 1 + 1 + 1 + 1 = 6 := rfl

theorem dot_depth_hierarchy_step (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem finite_monoid_order_pos (m : Nat) :
    0 < m + 1 :=
  Nat.succ_pos m

theorem boolean_algebra_complement_inv (k : Int) :
    -(-k) = k :=
  Int.neg_neg k

theorem idempotent_subset_upper (e m : Nat) (h : e <= m) :
    0 <= m - e := by
  have _h := h
  exact Nat.zero_le (m - e)

theorem prefix_suffix_split (p s n : Nat) (h : p + s = n) :
    n - p = s := by
  rw [← h, Nat.add_comm p s, Nat.add_sub_cancel]

theorem polynomial_closure_add (c1 c2 : Nat) :
    c1 + c2 = c2 + c1 :=
  Nat.add_comm c1 c2

theorem subword_index_ordered (i j n : Nat) (h1 : i <= j) (h2 : j <= n) :
    0 <= n - i := by
  have _h12 := Nat.le_trans h1 h2
  exact Nat.zero_le (n - i)

theorem aperiodic_group_trivial : (1 : Nat) * 1 = 1 := rfl

theorem morphism_alphabet_pos (a : Nat) :
    0 < a + 1 :=
  Nat.succ_pos a

theorem left_zero_band_idempotent (e : Int) (h : e = e) :
    e - e = 0 := by
  rw [h, Int.sub_self]

theorem covering_set_size (l0 lb : Nat) :
    1 <= 1 + lb + l0 * 0 := by
  rw [Nat.mul_zero, Nat.add_zero]
  exact Nat.le_add_right 1 lb

theorem bpol_equation_balance (x y z : Int) :
    (x + y) - z = x + (y - z) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc]

theorem syntactic_monoid_bound (m1 m2 : Nat) (h : m1 <= m2) :
    m1 <= m2 + 2 :=
  Nat.le_trans h (Nat.le_trans (Nat.le_succ m2) (Nat.le_succ (m2 + 1)))

end BooleanPolyClosureDotDepth
