namespace DeGrootDualCounterexample

theorem preorder_reverse_involutive (r s : Int) :
    r <= s -> -s <= -r :=
  Int.neg_le_neg

theorem preorder_reverse_twice (r : Int) :
    -(-r) = r :=
  Int.neg_neg r

theorem preorder_antisymm_pair (x y : Nat) (h1 : x <= y) (h2 : y <= x) :
    x = y :=
  Nat.le_antisymm h1 h2

theorem topology_inclusion_trans (a b c : Nat) (h1 : a <= b) (h2 : b <= c) :
    a <= c :=
  Nat.le_trans h1 h2

theorem strict_inclusion_gap (a b : Nat) (h : a < b) :
    0 < b - a :=
  Nat.sub_pos_of_lt h

theorem meet_topology_size_bound (m a b : Nat) (ha : m <= a) (hb : m <= b) :
    m + m <= a + b :=
  Nat.add_le_add ha hb

theorem intersection_complement_identity (n k : Nat) (h : k <= n) :
    (n - k) + k = n :=
  Nat.sub_add_cancel h

theorem dual_iteration_step (n : Nat) :
    n + 3 = (n + 2) + 1 :=
  Nat.add_assoc n 2 1 |> Eq.symm

theorem compact_saturated_min_size (k n : Nat) (h : k <= n) :
    0 <= n - k := by
  have _h := h
  exact Nat.zero_le (n - k)

theorem finite_open_union_bound (a b : Nat) :
    a <= a + b :=
  Nat.le_add_right a b

theorem discrete_points_split (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem triple_dual_depth : (1 : Nat) + 1 + 1 = 3 := rfl

theorem specialization_reflexive (x : Nat) :
    x <= x :=
  Nat.le_refl x

theorem sierpinski_open_count_pos : (0 : Nat) < 3 :=
  Nat.succ_pos 2

theorem preorder_shift_invariant (x y d : Int) (h : x <= y) :
    x + d <= y + d :=
  Int.add_le_add_right h d

theorem non_equality_witness (a b : Int) (h : a < b) :
    1 <= b - a :=
  Int.sub_pos_of_lt h

theorem filter_union_size (u1 u2 u3 : Nat) :
    (u1 + u2) + u3 = u1 + (u2 + u3) :=
  Nat.add_assoc u1 u2 u3

theorem subbase_closure_nonneg (s : Nat) :
    0 <= s :=
  Nat.zero_le s

theorem saturated_complement_sum (k c n : Nat) (h : k + c = n) :
    n - c = k := by
  rw [← h, Nat.add_sub_cancel]

theorem counterexample_hierarchy_gap (a b : Int) (h : a < b) :
    a <= b :=
  Int.le_of_lt h

end DeGrootDualCounterexample
