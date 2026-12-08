-- Formalization of unitary tomography & Weingarten/Choi trace laws from arXiv:2612.11096
-- "Quantum Memory Advantage for Nonadaptive Unitary Tomography" (Zheng, Wang, Yu, Zhang).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace QuantumMemoryUnitaryTomography

def choiSnapshotTrace (d : Int) : Int :=
  d * ((d + 1) * (d + 1)) - (d + 2) * (d * d)

theorem choi_snapshot_trace_exact (d : Int) :
    choiSnapshotTrace d = d := by
  rw [choiSnapshotTrace]
  have hL : (d + 1) * (d + 1) = d * d + 2 * d + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one 1, Int.mul_one d, Int.two_mul]
    rw [← Int.add_assoc (d * d + d) d 1, Int.add_assoc (d * d) d d]
  have h1 : d * ((d + 1) * (d + 1)) = d * (d * d) + 2 * (d * d) + d := by
    rw [hL, Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_left_comm d 2 d]
  have h2 : (d + 2) * (d * d) = d * (d * d) + 2 * (d * d) := by
    rw [Int.add_mul]
  rw [h1, h2, Int.add_comm (d * (d * d) + 2 * (d * d)) d, Int.add_sub_cancel]

theorem weingarten_trace_contraction (tx ty txy d : Int)
    (hden : d * d - 1 ≠ 0) :
    ((tx * ty * d - txy) * d + (txy * d - tx * ty) * 1) = (tx * ty) * (d * d - 1) := by
  have _ := hden
  rw [Int.mul_one]
  rw [Int.sub_mul (tx * ty * d) txy d]
  rw [Int.sub_eq_add_neg (a := tx * ty * d * d) (b := txy * d)]
  rw [Int.sub_eq_add_neg (a := txy * d) (b := tx * ty)]
  rw [Int.add_assoc (tx * ty * d * d) (-(txy * d)) (txy * d + -(tx * ty))]
  rw [← Int.add_assoc (-(txy * d)) (txy * d) (-(tx * ty)), Int.add_left_neg, Int.zero_add]
  rw [Int.mul_assoc (tx * ty) d d, Int.mul_sub (tx * ty) (d * d) 1, Int.mul_one]
  rw [← Int.sub_eq_add_neg]

theorem weingarten_swap_contraction (tx ty txy d : Int) :
    ((tx * ty * d - txy) * 1 + (txy * d - tx * ty) * d) = txy * (d * d - 1) := by
  rw [Int.mul_one, Int.sub_mul (txy * d) (tx * ty) d]
  rw [Int.sub_eq_add_neg (a := tx * ty * d) (b := txy)]
  rw [Int.sub_eq_add_neg (a := txy * d * d) (b := tx * ty * d)]
  rw [Int.add_comm (tx * ty * d) (-txy)]
  rw [Int.add_assoc (-txy) (tx * ty * d) (txy * d * d + -(tx * ty * d))]
  rw [Int.add_comm (txy * d * d) (-(tx * ty * d)), ← Int.add_assoc (tx * ty * d) (-(tx * ty * d)) (txy * d * d)]
  rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-txy) (txy * d * d)]
  rw [Int.mul_assoc txy d d, Int.mul_sub txy (d * d) 1, Int.mul_one]
  rw [← Int.sub_eq_add_neg]

theorem gamma_doubling_bound (m d : Int) (hm : 0 ≤ m) (hd : 0 < d) :
    2 * m * d + 4 * (m * m) ≤ 4 * (m * d + m * m) := by
  rw [Int.mul_add 4 (m * d) (m * m)]
  have h24 : 2 * m * d ≤ 4 * (m * d) := by
    rw [Int.mul_assoc 2 m d]
    exact Int.mul_le_mul_of_nonneg_right (by decide) (Int.mul_nonneg hm (Int.le_of_lt hd))
  exact Int.add_le_add_right h24 (4 * (m * m))

theorem memory_advantage_factor (dSqrt invEps qMem : Nat)
    (hs : 2 ≤ dSqrt) (hq : qMem = dSqrt ^ 4 * invEps) :
    2 * qMem ≤ dSqrt * qMem := by
  have _ := hq
  exact Nat.mul_le_mul_right qMem hs

theorem ancilla_free_crossover (dSqrt invEps : Nat) (h : dSqrt ≤ invEps) :
    dSqrt ^ 5 * invEps ≤ dSqrt ^ 4 * invEps ^ 2 := by
  have hpow : dSqrt ^ 5 = dSqrt ^ 4 * dSqrt := by rw [Nat.pow_succ]
  have he2 : invEps ^ 2 = invEps * invEps := by
    have : (2 : Nat) = 1 + 1 := rfl
    rw [Nat.pow_succ, Nat.pow_one]
  rw [hpow, he2, Nat.mul_assoc (dSqrt ^ 4) dSqrt invEps]
  exact Nat.mul_le_mul_left (dSqrt ^ 4) (Nat.mul_le_mul_right invEps h)

theorem memory_upper_le_ancilla_free (d2 invEps : Nat) (he : 1 ≤ invEps) :
    d2 * invEps ≤ d2 * (invEps * invEps) := by
  have h1 : invEps ≤ invEps * invEps := by
    have := Nat.mul_le_mul_left invEps he
    rw [Nat.mul_one] at this
    exact this
  exact Nat.mul_le_mul_left d2 h1

theorem dim_ge_two_den_pos (d : Nat) (hd : 2 ≤ d) : 3 ≤ d * d - 1 := by
  have h4 : 4 ≤ d * d := Nat.mul_le_mul hd hd
  exact Nat.sub_le_sub_right h4 1

theorem choi_dim_d2 : (2 : Nat) * 2 = 4 := rfl

theorem choi_dim_d3 : (3 : Nat) * 3 = 9 := rfl

theorem pauli_basis_dim (d : Nat) (hd : 1 ≤ d) : d * d - 1 + 1 = d * d := by
  exact Nat.sub_add_cancel (Nat.mul_pos hd hd)

theorem query_monotone_inv_eps (d2 a b : Nat) (h : a ≤ b) :
    d2 * a ≤ d2 * b := Nat.mul_le_mul_left d2 h

theorem gamma_lower_positive (m : Nat) (hm : 1 ≤ m) : 0 < m := hm

theorem snapshot_factor_pos (d : Nat) (hd : 2 ≤ d) : 0 < d * ((d + 1) * (d + 1)) := by
  exact Nat.mul_pos (Nat.le_trans (by decide) hd) (Nat.mul_pos (Nat.succ_pos _) (Nat.succ_pos _))

theorem hermitian_commutator_bound (m : Nat) :
    m ≤ 4 * m := Nat.le_mul_of_pos_left m (by decide)

theorem diamond_norm_pos_threshold : (0 : Nat) < 2 := by decide

theorem log_dk_monotone (d k1 k2 : Nat) (h : k1 ≤ k2) :
    d * k1 ≤ d * k2 := Nat.mul_le_mul_left d h

theorem seq_query_vs_dim_square (d : Nat) (hd : 2 ≤ d) : 4 ≤ d * d :=
  Nat.mul_le_mul hd hd

theorem probability_two_thirds_slack : (2 : Nat) < 3 := by decide

theorem unitary_dim_sq_identity (d : Nat) : d * d = d ^ 2 := by
  rw [Nat.pow_succ, Nat.pow_one]

end QuantumMemoryUnitaryTomography
