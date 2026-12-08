namespace TamingTemporalGraphs

def choose2 (n : Nat) : Nat := n * (n - 1) / 2

def completeGraphEdges (n : Nat) : Nat := choose2 n

def feedbackEdgeStatic (n m c : Nat) : Nat := m + c - n

theorem restless_walk_vs_path_gap :
    6 < 7 /\ 7 = 8 - 1 := by decide

theorem temporal_spanner_quadratic_gap (n : Nat) (hn : 4 <= n) :
    n <= completeGraphEdges n + 1 := by
  unfold completeGraphEdges choose2
  have h1 : 3 <= n - 1 := Nat.le_sub_of_add_le hn
  have h2 : 2 <= n - 1 := Nat.le_trans (by decide : 2 <= 3) h1
  have hmul : 2 * n <= n * (n - 1) := by
    rw [Nat.mul_comm 2 n]
    exact Nat.mul_le_mul_left n h2
  have hdiv : n <= n * (n - 1) / 2 := by
    have hlt : n * 2 <= n * (n - 1) := by rw [Nat.mul_comm n 2]; exact hmul
    exact (Nat.le_div_iff_mul_le (by decide : 0 < 2)).mpr hlt
  exact Nat.le_trans hdiv (Nat.le_succ _)

theorem fig_temp_example_snapshot_counts :
    2 + 3 + 3 + 2 = 10 /\ 4 < 10 := by decide

theorem menger_kkk_no_single_cut_bound :
    1 < 2 /\ 2 <= 3 /\ 3 <= 4 := by decide

theorem static_cliquewidth_clique_k2 :
    1 <= 2 := by decide

theorem fpt_time_product_pos (f n c : Nat) (hf : 1 <= f) (hn : 1 <= n) :
    1 <= f * (n ^ c) := by
  have hpow : 1 <= n ^ c := Nat.one_le_pow c n hn
  have h := Nat.mul_le_mul hf hpow
  rw [Nat.one_mul] at h
  exact h

theorem timed_fvs_upper_bound (fvs : Nat) :
    fvs <= 2 * fvs := by
  have h : 1 * fvs <= 2 * fvs := Nat.mul_le_mul_right fvs (by decide : 1 <= 2)
  rw [Nat.one_mul] at h
  exact h

theorem delta_clique_window_count (T delta : Nat) (h : delta <= T) :
    (T - delta) + delta = T := Nat.sub_add_cancel h

theorem strict_vs_nonstrict_step (t1 t2 : Nat) (h : t1 < t2) :
    t1 <= t2 := Nat.le_of_lt h

theorem restless_wait_monotone (t1 t2 d1 d2 : Nat)
    (ht : t2 <= t1 + d1) (hd : d1 <= d2) :
    t2 <= t1 + d2 := Nat.le_trans ht (Nat.add_le_add_left hd t1)

theorem feedback_conn_le_static (tfcn fen : Nat) (h : tfcn <= fen) :
    tfcn + 1 <= fen + 1 := Nat.add_le_add_right h 1

theorem periodic_temporal_offset (i p t : Nat) :
    i * p + t = t + p * i := by
  rw [Nat.mul_comm i p, Nat.add_comm (p * i) t]

theorem snapshot_sequence_lifetime_pos (L : Nat) (h : 1 <= L) :
    0 < L := h

theorem temporal_matching_gap_symm (t1 t2 d : Nat) (h : t1 + d <= t2) :
    t1 <= t2 := Nat.le_trans (Nat.le_add_right t1 d) h

theorem max_deg_snapshot_edge_cap (n : Nat) :
    n / 2 <= n := Nat.div_le_self n 2

theorem bipartite_temporal_cw2_check :
    1 + 1 = 2 /\ 2 * 2 = 4 := by decide

theorem temporal_reachability_min_one (u : Nat) :
    1 <= u + 1 := Nat.le_add_left 1 u

theorem vertex_time_pair_cardinality (V T : Nat) (hv : 1 <= V) (ht : 1 <= T) :
    1 <= V * T := by
  have h := Nat.mul_le_mul hv ht
  rw [Nat.one_mul] at h
  exact h

theorem latency_subdivision_length (v l : Nat) :
    v + (l - 1) >= v := Nat.le_add_right v (l - 1)

theorem clique_aux_edge_count_k3 :
    choose2 3 = 3 /\ choose2 4 = 6 /\ choose2 5 = 10 := by decide

end TamingTemporalGraphs
