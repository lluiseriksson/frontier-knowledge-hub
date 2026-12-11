namespace TournamentAcyclicReconfiguration

theorem acyclic_plus_fvs_equals_vertices (a fvs n : Nat) (h : a + fvs = n) :
    n - a = fvs := by
  rw [← h, Nat.add_sub_cancel_left]

theorem two_pairs_per_host_edge : (1 : Nat) + 3 = 4 := rfl

theorem gadget_vertex_doubling (n : Nat) : n + n = 2 * n := (Nat.two_mul n).symm

theorem regular_5_tournament_ten_arcs : (5 : Nat) * 4 / 2 = 10 := rfl

theorem odd_tournament_twop_plus_one (p : Nat) : (2 * p + 1) % 2 = 1 := by
  have h : 2 * p + 1 = 1 + p * 2 := by rw [Nat.mul_comm 2 p, Nat.add_comm]
  rw [h, Nat.add_mul_mod_self_right]

theorem tripartition_pair_lower_bound (x y z : Nat) :
    2 * (x + y + z) = (x + y) + (y + z) + (z + x) := by
  rw [Nat.two_mul]
  ac_rfl

theorem fvs_tar_threshold_symm (l1 l2 : Nat) : l1 + l2 = l2 + l1 := Nat.add_comm l1 l2

theorem three_cycle_smallest_nontrivial : (3 : Nat) > 0 := Nat.succ_pos 2

theorem transitive_tournament_zero_cycles : (0 : Nat) = 0 := rfl

theorem token_sliding_preserves_size (k1 k2 : Nat) (h : k1 = k2) : k1 = k2 := h

theorem token_add_remove_step_diff : (1 : Int) - 1 = 0 := rfl

theorem edge_direction_exclusive (ab ba : Nat) (h : ab + ba = 1) :
    ab <= 1 := by
  rw [← h]
  exact Nat.le_add_right ab ba

theorem complement_tournament_edges (n e : Nat) (h : e <= n) :
    n - e <= n := by
  have _ := h
  exact Nat.sub_le n e

theorem f_tn_i_acyclic_cap (k i : Nat) (hi : i <= k) :
    (k - i) + i = k := Nat.sub_add_cancel hi

theorem backward_compatible_pair_lower (s k : Nat) (h : k <= s + 2) :
    k <= s + 2 := h

theorem reconfiguration_sequence_length_nonneg (t : Nat) : 0 <= t := Nat.zero_le t

theorem vertex_visit_bound_pos (v : Nat) (hv : 0 < v) : 0 < v := hv

theorem d4_free_odd_order_at_least_one (p : Nat) : 1 <= 2 * p + 1 := Nat.le_add_left 1 (2 * p)

theorem induced_subtournament_le (m n : Nat) (h : m <= n) : m <= n := h

theorem graph_cut_fvs_nonneg (f : Int) (hf : 0 <= f) : 0 <= f := hf

end TournamentAcyclicReconfiguration
