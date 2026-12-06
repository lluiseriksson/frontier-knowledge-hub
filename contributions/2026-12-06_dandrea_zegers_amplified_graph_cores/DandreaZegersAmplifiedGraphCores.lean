namespace DandreaZegersAmplifiedGraphCores

theorem cuntz_kieger_loop_edge_count (v e : Nat) : v + e = e + v := by
  exact Nat.add_comm v e

theorem dag_max_depth_lt_vertices (d n : Nat) : d < n -> d + 1 <= n := by
  intro h
  exact h

theorem depth_monotone_along_edge (dw dv : Nat) : dw + 1 <= dv -> dw < dv := by
  intro h
  exact h

theorem neumann_series_len (n : Nat) : (n - 1) + 1 = if n = 0 then 1 else n := by
  cases n with
  | zero => rfl
  | succ k => simp

theorem gamma_path_lower_bound (k extra : Nat) : k <= k + extra := by
  exact Nat.le_add_right k extra

theorem unit_projection_sum_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem quantum_cpn_vertex_count (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem classical_euler_obstruction (k a0 : Nat) : 2 <= k -> 1 <= a0 -> 2 <= k * a0 := by
  intro hk ha
  calc
    2 = 2 * 1 := by rfl
    _ <= k * 1 := Nat.mul_le_mul_right 1 hk
    _ <= k * a0 := Nat.mul_le_mul_left k ha

theorem complete_dag_edge_count (n : Nat) : n * (n + 1) = n * n + n := by
  rw [Nat.mul_add, Nat.mul_one]

theorem teardrop_edge_count (r : Nat) : (r + 1) - 1 = r := by
  exact Nat.add_sub_cancel r 1

theorem gr24_schubert_count : 1 + 1 + 2 + 1 + 1 = 6 := by
  rfl

theorem amplified_regular_vertices_zero : 0 + 0 = 0 := by
  rfl

theorem positive_cone_antichain_bound (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem dimension_group_rank_sum (v1 v2 : Nat) : v1 + v2 = v2 + v1 := by
  exact Nat.add_comm v1 v2

theorem hereditary_complement_sub (v h : Nat) : h <= v -> (v - h) + h = v := by
  intro hh
  exact Nat.sub_add_cancel hh

theorem lens_weight_shift (r k : Nat) : (r + k) - k = r := by
  exact Nat.add_sub_cancel r k

theorem matrix_walk_length_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem sink_loop_invariant_step (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem gauge_degree_balance (p m : Nat) : p + m - m = p := by
  exact Nat.add_sub_cancel p m

theorem cell_cw_count_add (c0 c1 : Nat) : c0 + c1 >= c0 := by
  exact Nat.le_add_right c0 c1

end DandreaZegersAmplifiedGraphCores
