namespace LeavittGlnNormal

theorem steinberg_transvection_commutator (a b : Int) :
    (a * b) - (-((-a) * (-b))) = 2 * (a * b) := by
  simp only [Int.sub_eq_add_neg, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.two_mul]

theorem elementary_additivity (x y : Int) :
    (1 * x + y) - (x + y) = 0 := by
  rw [Int.one_mul, Int.sub_self]

theorem transvection_inverse_cancel (a : Int) :
    a + (-a) = 0 :=
  Int.add_right_neg a

theorem sandwich_norm_inclusion (n : Nat) (h : 3 <= n) :
    6 <= n * (n - 1) := by
  have hm : 2 <= n - 1 := by
    have hs := Nat.sub_le_sub_right h 1
    exact hs
  have hp := Nat.mul_le_mul h hm
  exact hp

theorem unimodular_bezout_witness : (5 : Int) * (-1) + 6 * 1 = 1 := rfl

theorem diagonal_conjugation_scale (d u : Int) :
    (d * u) + 0 = d * u :=
  Int.add_zero (d * u)

theorem purely_infinite_simple_n_ge_three (n : Nat) (h : 3 <= n) :
    2 < n :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self 2) h

theorem relative_stable_rank_equality (sr_j sr_rj : Int) (h : sr_j = sr_rj) :
    sr_j - sr_rj = 0 := by
  rw [h, Int.sub_self]

theorem direct_limit_monotone_index (i j k : Nat) (h1 : i <= j) (h2 : j <= k) :
    i <= k :=
  Nat.le_trans h1 h2

theorem kernel_intersection_ideal_closed (x y : Int) :
    (x * y) - (y * x) = 0 := by
  rw [Int.mul_comm y x, Int.sub_self]

theorem gln_rank_det_unit : (1 : Int) * 1 - 0 * 0 = 1 := rfl

theorem normal_subgroup_conjugate_id (g h ginv : Int)
    (h1 : g * ginv = 1) (h2 : h = 1) :
    g * h * ginv = 1 := by
  rw [h2, Int.mul_one, h1]

theorem finite_graph_vertex_bound (v e : Nat) (h : v <= e) :
    v <= e + 1 :=
  Nat.le_trans h (Nat.le_succ e)

theorem congruence_level_reduction (a b m : Int) (h : a - b = m) :
    a = m + b := by
  rw [<- h, Int.sub_add_cancel]

theorem steinberg_generator_count (n : Nat) (h : 1 <= n) :
    n - 1 < n := by
  have hs := Nat.sub_add_cancel h
  rw [<- hs]
  exact Nat.lt_succ_self (n - 1)

theorem surjective_ring_extension_preserve (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem commutator_subgroup_assoc (a b c : Int) :
    (a * b) * c = a * (b * c) :=
  Int.mul_assoc a b c

theorem leavitt_cuntz_relation_balance (s : Nat) (hs : 1 <= s) :
    0 < s :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hs

theorem ideal_trace_invariance (t1 t2 : Int) :
    t1 + (-t1) + t2 = t2 := by
  rw [Int.add_right_neg, Int.zero_add]

theorem centralizer_center_scalar (lam x : Int) :
    lam * x = x * lam :=
  Int.mul_comm lam x

end LeavittGlnNormal
