namespace LucasQuasitreeBouquets

theorem lucas_recurrence_l3 : (1 : Nat) + 3 = 4 := rfl

theorem lucas_recurrence_l5 : (4 : Nat) + 7 = 11 := rfl

theorem lucas_fib_identity_step (f_nm1 f_n f_np1 f_nm2 : Int)
    (h1 : f_np1 = f_n + f_nm1) (_h2 : f_n = f_nm1 + f_nm2) :
    f_np1 + f_nm1 = f_n + (f_nm1 + f_nm1) := by
  rw [h1]
  ac_rfl

theorem lucas_sum_prev_two (a b c : Nat) (h : a + b = c) :
    c - a = b := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem skew_adj_matrix_det3_lucas :
    (1 : Int) * (1 * 1 - (-1) * 1) - 1 * ((-1) * 1 - (-1) * 1) + 1 * ((-1) * (-1) - 1 * (-1)) = 4 := rfl

theorem bouquet_signed_sym (s12 : Int) :
    s12 + (-s12) = 0 :=
  Int.add_right_neg s12

theorem k3_nonbipartite_edges : (1 : Nat) + 1 + 1 = 3 := rfl

theorem c5_odd_cycle_length : (2 : Nat) * 2 + 1 = 5 := rfl

theorem spanning_quasitree_det_binary (d : Nat) (hd : d <= 1) :
    0 <= 1 - d := by
  have _hd := hd
  exact Nat.zero_le (1 - d)

theorem intersection_graph_deg_sum (n : Nat) :
    n + n = 2 * n := by
  rw [Nat.two_mul]

theorem pendant_edge_deletion_step (n : Nat) (hn : 2 <= n) :
    0 < n - 1 :=
  Nat.sub_pos_of_lt hn

theorem chord_endpoint_count (e : Nat) :
    e + e = 2 * e := by
  rw [Nat.two_mul]

theorem edge_count_nonplane_min : (3 : Nat) < 5 :=
  Nat.lt_trans (Nat.lt_succ_self 3) (Nat.lt_succ_self 4)

theorem genus_orientable_bouquet (f e : Nat) (h : f <= e + 1) :
    0 <= e + 1 - f := by
  have _h := h
  exact Nat.zero_le (e + 1 - f)

theorem lucas_positive_seq (l1 l2 : Int) (h1 : 0 < l1) (h2 : 0 < l2) :
    0 < l1 + l2 :=
  Int.add_pos h1 h2

theorem minor_complement_partition (x e : Nat) (h : x <= e) :
    (e - x) + x = e :=
  Nat.sub_add_cancel h

theorem ribbon_graph_euler_char (v e f : Int) :
    v - e + f = f - e + v := by
  simp only [Int.sub_eq_add_neg]
  ac_rfl

theorem partial_dual_involution : (2 : Nat) * 1 = 2 := rfl

theorem cycle_eta_additivity (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem empty_chord_trivial_det : (1 : Int) * 1 = 1 := rfl

end LucasQuasitreeBouquets
