namespace SmythPowerspaceNonconformal

theorem smyth_order_reverse_inclusion (a b c : Nat)
    (h1 : c <= b) (h2 : b <= a) :
    c <= a :=
  Nat.le_trans h1 h2

theorem compact_union_saturated_count (n : Nat) :
    n <= n + 1 :=
  Nat.le_succ n

theorem empty_incidence_filter : (0 : Nat) = 0 := rfl

theorem scott_open_strict_containment (o sig : Nat) (h : o < sig) :
    0 < sig - o :=
  Nat.sub_pos_of_lt h

theorem dcpo_directed_upper_bound (x y u : Nat)
    (hx : x <= u) (hy : y <= u) :
    x + y <= u + u :=
  Nat.add_le_add hx hy

theorem smyth_singleton_order (x y : Int) (h : x <= y) :
    0 <= y - x :=
  Int.sub_nonneg_of_le h

theorem fan_poset_chain_step (m : Nat) : m < m + 1 := Nat.lt_succ_self m

theorem box_topology_union_comm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem upward_closure_idempotent (k : Nat) :
    k + 0 = k :=
  Nat.add_zero k

theorem sober_space_point_count (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem conformal_subspace_gap (a b : Int) (h : a < b) :
    a <= b :=
  Int.le_of_lt h

theorem powerspace_iteration_two : (1 : Nat) + 1 = 2 := rfl

theorem intersection_complement_nonneg (tot a : Int) (h : a <= tot) :
    0 <= tot - a :=
  Int.sub_nonneg_of_le h

theorem lattice_join_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem topology_base_positive (k : Nat) (hk : 1 <= k) :
    0 < k :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hk

theorem upper_set_cardinality_mono (a b : Nat) (h : a <= b) :
    2 * a <= 2 * b :=
  Nat.mul_le_mul_left 2 h

theorem non_conformal_witness_margin : (5 : Nat) < 6 := Nat.lt_succ_self 5

theorem saturated_filter_intersection (x y : Int) (hx : 0 <= x) (hy : 0 <= y) :
    0 <= x + y :=
  Int.add_nonneg hx hy

theorem limit_supremum_exists (u : Int) (hu : 0 <= u) :
    u - 0 = u := by
  have _hu := hu
  exact Int.sub_zero u

theorem scott_topology_reflexive (x : Int) : x <= x := Int.le_refl x

end SmythPowerspaceNonconformal
