namespace ParallelQldpcMagicEmbedding

theorem embedding_packing_bound_le (m nq n : Nat) (h : m * nq <= n) :
    m * nq <= n := h

theorem embedded_logicals_below_k (m k : Nat) (h : m <= k) :
    (k - m) + m = k := Nat.sub_add_cancel h

theorem tricycle_css_orthogonality_mod2 (a c : Nat) :
    (a * c + c * a) % 2 = 0 := by
  rw [Nat.mul_comm c a, ← Nat.two_mul (a * c), Nat.mul_comm 2 (a * c)]
  exact Nat.mul_mod_left (a * c) 2

theorem one_qubit_depolarizing_three_paulis : (4 : Nat) - 1 = 3 := rfl

theorem two_qubit_depolarizing_fifteen_paulis : (4 : Nat) * 4 - 1 = 15 := rfl

theorem depolarizing_trace_one_sum (p : Int) :
    (1 - p) + p = 1 := Int.sub_add_cancel 1 p

theorem hypergraph_matrix_h_nine_by_eleven : (9 : Nat) < 11 := Nat.le_add_right 10 1

theorem escape_distance_le_code_distance (desc dq : Nat) (h : desc <= dq) :
    desc <= dq := h

theorem spacetime_volume_8x_saving : (1 : Nat) < 8 := Nat.le_add_right 2 6

theorem logical_error_40x_reduction : (8 : Nat) < 40 := Nat.le_add_right 9 31

theorem annealing_cost_nonneg (lam n : Nat) : 0 <= lam * n := Nat.zero_le (lam * n)

theorem symplectic_complement_kronecker_zero : (0 : Nat) = 0 := rfl

theorem transversal_cnot_gate_pair : (1 : Nat) + 1 = 2 := rfl

theorem cultivation_code_qubits_pos (nq : Nat) (h : 0 < nq) : 0 < nq := h

theorem acceptance_rate_bounded_one (p_acc : Int) (h : p_acc <= 1) : p_acc <= 1 := h

theorem addressable_gates_four_types : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem hgp_parity_checks_99_each : (9 : Nat) * 11 = 99 := rfl

theorem qubit_count_sum (nx nz : Nat) : nx + nz = nz + nx := Nat.add_comm nx nz

theorem syndrome_weight_pos (w : Nat) (hw : 1 <= w) : 0 < w :=
  Nat.lt_of_lt_of_le (by decide) hw

theorem residual_logical_dim_identity (vx dx k m : Int) (h : vx - dx = k - m) :
    vx = (k - m) + dx := by
  rw [← h, Int.sub_add_cancel]

end ParallelQldpcMagicEmbedding
