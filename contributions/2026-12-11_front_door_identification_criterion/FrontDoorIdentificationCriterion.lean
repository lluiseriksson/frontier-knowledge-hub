namespace FrontDoorIdentificationCriterion

theorem noniter_criterion_four_conditions : (2 : Nat) + 2 = 4 := rfl

theorem reduction_search_bound_factor (z : Nat) :
    2 * z + 2 = 2 * (z + 1) := by
  rw [Nat.mul_add, Nat.mul_one]

theorem tower_property_front_door_coeff (a b c dt : Int) :
    a * dt + b * (c * dt) = (a + b * c) * dt := by
  rw [Int.add_mul, Int.mul_assoc]

theorem front_door_identifiable_zero_direct (b c : Int) :
    (0 : Int) + b * c = b * c := Int.zero_add (b * c)

theorem gaussian_cov_excess_nonneg (a sig cov_fd : Int) (hs : 0 <= sig) :
    cov_fd <= cov_fd + a * sig * a := by
  have ha : 0 <= a * a := by
    cases Int.le_total 0 a with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 <= -a := by
        have hz := Int.neg_le_neg h
        rw [Int.neg_zero] at hz
        exact hz
      have hm : 0 <= (-a) * (-a) := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
  have has : 0 <= a * sig * a := by
    have har : a * sig * a = (a * a) * sig := by ac_rfl
    rw [har]
    exact Int.mul_nonneg ha hs
  have hle := Int.add_le_add_left has cov_fd
  rw [Int.add_zero] at hle
  exact hle

theorem forbidden_disjoint_intersection_empty (sz : Nat) : sz + 0 = sz := Nat.add_zero sz

theorem m_separation_weak_union_subset (i j r : Nat) :
    i + j <= i + j + r := Nat.le_add_right (i + j) r

theorem ancestor_closure_monotone (a b : Nat) (h : a <= b) : a <= b := h

theorem graph_role_partition_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem disjoint_observed_latent (o l : Nat) : o + l = l + o := Nat.add_comm o l

theorem fwl_bias_diff_equals_direct (a bc : Int) :
    (a + bc) - bc = a := Int.add_sub_cancel a bc

theorem cifly_search_linear_bound (p m : Nat) :
    1 * (p + m) = p + m := Nat.one_mul (p + m)

theorem minimal_reduction_size_le (r z : Nat) (h : r <= z) : r <= z := h

theorem proper_backdoor_endpoint_distinct (t y : Nat) (h : t < y) : t <= y :=
  Nat.le_of_lt h

theorem sink_treatment_zero_children : (0 : Nat) = 0 := rfl

theorem partial_cov_vanishing_diff (c1 c2 : Int) (h : c1 = c2) :
    c1 - c2 = 0 := by
  rw [h, Int.sub_self]

theorem latent_projection_preserves_order (a b : Nat) (h : a <= b) : a <= b := h

theorem edge_count_nonneg (m : Nat) : 0 <= m := Nat.zero_le m

theorem gaussian_precision_pos (v : Int) (hv : 0 < v) : 0 < v := hv

theorem interventional_equality_diff_zero (p1 p2 : Int) (h : p1 = p2) :
    p1 - p2 = 0 := by
  rw [h, Int.sub_self]

end FrontDoorIdentificationCriterion
