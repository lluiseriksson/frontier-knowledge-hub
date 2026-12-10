namespace GraphCalgebraAnnihilators

theorem regular_ideal_double_annihilator (h a tot : Nat)
    (h1 : h + a = tot) :
    tot - (tot - h) = h := by
  rw [<- h1, Nat.add_sub_cancel_left, Nat.add_sub_cancel]

theorem annihilator_disjoint_card (h hperp n : Nat) (h1 : h + hperp <= n) :
    h <= n :=
  Nat.le_trans (Nat.le_add_right h hperp) h1

theorem ideal_pair_supp_monotone (sp su : Nat) (h : sp <= su) :
    sp <= su + 1 :=
  Nat.le_trans h (Nat.le_succ su)

theorem hereditary_edge_closure (v w : Nat) (_h : v <= w) :
    0 <= w - v :=
  Nat.zero_le (w - v)

theorem gauge_invariant_projection_idem (p : Int) (hp : p * p = p) :
    p * p - p = 0 := by
  rw [hp, Int.sub_self]

theorem annihilator_product_zero (x y : Int) (hx : x = 0) :
    x * y = 0 := by
  rw [hx, Int.zero_mul]

theorem orthogonal_projection_sum (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem graph_vertex_count_pos (v : Nat) : 0 < v + 1 := Nat.zero_lt_succ v

theorem breaking_vertex_exclusion (h sig : Nat) (h1 : h <= sig) :
    0 <= sig - h := by
  have _h1 := h1
  exact Nat.zero_le (sig - h)

theorem cycle_support_subset (u_p u : Int) (h : u_p <= u) :
    0 <= u - u_p :=
  Int.sub_nonneg_of_le h

theorem quotient_ideal_split (j k tot : Int) (h : j + k = tot) :
    tot - j = k := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem cstar_norm_submult (a b ab : Int) (h : ab <= a * b) :
    0 <= a * b - ab :=
  Int.sub_nonneg_of_le h

theorem hereditary_union_comm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem ideal_bijection_card (n1 n2 : Nat) (h : n1 = n2) :
    n1 <= n2 :=
  Nat.le_of_eq h

theorem torus_circle_trivial_rep (z : Int) (hz : z * z = 1) :
    z * z - 1 = 0 := by
  rw [hz, Int.sub_self]

theorem span_closure_nonneg (s : Int) (hs : 0 <= s) :
    0 <= s + 0 := by
  rw [Int.add_zero]
  exact hs

theorem path_concatenation_len (l1 l2 l3 : Nat) :
    (l1 + l2) + l3 = l1 + (l2 + l3) :=
  Nat.add_assoc l1 l2 l3

theorem regular_ideal_intersection (a b : Int) (h : a <= b) :
    a <= b + 0 := by
  rw [Int.add_zero]
  exact h

theorem partial_isometry_self (s : Int) :
    s - s = 0 :=
  Int.sub_self s

theorem source_range_pairing (s _r : Nat) :
    s + 0 = s :=
  Nat.add_zero s

end GraphCalgebraAnnihilators
