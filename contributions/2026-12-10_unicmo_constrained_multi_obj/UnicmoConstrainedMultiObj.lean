namespace UnicmoConstrainedMultiObj

theorem constraint_violation_sum_nonneg (c1 c2 c3 : Int)
    (h1 : 0 <= c1) (h2 : 0 <= c2) (h3 : 0 <= c3) :
    0 <= c1 + c2 + c3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem feasible_solution_cv_zero : (0 : Int) + 0 + 0 = 0 := rfl

theorem hypervolume_pareto_addition_strict (hv add_area : Int)
    (h : 0 < add_area) :
    hv < hv + add_area :=
  Int.lt_add_of_pos_right hv h

theorem differential_mutation_affine_sum (a : Int) :
    (1 : Int) + a - a = 1 :=
  Int.add_sub_cancel 1 a

theorem conditional_flow_velocity_diff (y z : Int) :
    z + (y - z) = y := by
  rw [Int.sub_eq_add_neg, Int.add_comm y (-z)]
  have hz : z + -z = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have ha : z + (-z + y) = (z + -z) + y := (Int.add_assoc z (-z) y).symm
  rw [ha, hz, Int.zero_add]

theorem hv_ratio_seven_of_eight : (7 : Nat) < 8 := Nat.le_refl 8

theorem feasible_strictly_dominates_infeasible (cv_f cv_inf : Int)
    (hf : cv_f = 0) (hi : 0 < cv_inf) :
    cv_f < cv_inf := by
  rw [hf]
  exact hi

theorem pareto_objective_count_pos (m : Nat) :
    0 < m + 1 :=
  Nat.succ_pos m

theorem clipping_box_interval_margin (lo hi : Int) (h : lo <= hi) :
    0 <= hi - lo :=
  Int.sub_nonneg_of_le h

theorem search_context_window_advance (t : Nat) :
    t < t + 1 :=
  Nat.lt_succ_self t

theorem group_routing_weight_scale (w : Int) :
    w * 1 = w :=
  Int.mul_one w

theorem population_pool_comm (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem equality_constraint_residual_zero (h : Int) :
    h - h = 0 :=
  Int.sub_self h

theorem trajectory_len_assoc (l1 l2 l3 : Nat) :
    (l1 + l2) + l3 = l1 + (l2 + l3) :=
  Nat.add_assoc l1 l2 l3

theorem diversity_crowd_distance_nonneg (d : Int) (h : 0 <= d) :
    0 <= d + d :=
  Int.add_nonneg h h

theorem cfm_frobenius_sq_nonneg (e : Int) :
    0 <= e * e := by
  match Int.le_total 0 e with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem dimension_scaling_monotone (d1 d2 : Nat) (h : d1 <= d2) :
    d1 <= d2 + 1 :=
  Nat.le_trans h (Nat.le_succ d2)

theorem feasible_mask_binary_cap (f tot : Nat) (h : f <= tot) :
    0 <= tot - f := by
  have _h := h
  exact Nat.zero_le (tot - f)

theorem mutation_scale_pos (a df : Int) (ha : 0 < a) (hd : 0 < df) :
    0 < a * df :=
  Int.mul_pos ha hd

theorem reference_point_shift (r dr : Int) :
    (r + dr) - dr = r :=
  Int.add_sub_cancel r dr

end UnicmoConstrainedMultiObj
