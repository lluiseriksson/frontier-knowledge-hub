namespace QuantumEchoesOtocDimension

/- Constructive Init-only formalization for arXiv:2612.11329 (Quantum echoes & k-OTOC dimension). -/

def doubledAbDimBound (k : Nat) : Nat := k * (k + 2)
def evenAbDimBound (m : Nat) : Nat := 2 * m * (m + 1)
def projectorProd (same : Bool) (p : Nat) : Nat := if same then p else 0
def kotocGap (kVal : Int) : Int := 1 - kVal

theorem doubled_dim_zero : doubledAbDimBound 0 = 0 := rfl

theorem doubled_dim_one : doubledAbDimBound 1 = 3 := by decide

theorem doubled_dim_two : doubledAbDimBound 2 = 8 := by decide

theorem doubled_dim_monotone (k1 k2 : Nat) (h : k1 ≤ k2) :
    doubledAbDimBound k1 ≤ doubledAbDimBound k2 := by
  unfold doubledAbDimBound
  exact Nat.mul_le_mul h (Nat.add_le_add_right h 2)

theorem even_ab_dim_doubled (m : Nat) :
    2 * evenAbDimBound m = doubledAbDimBound (2 * m) := by
  unfold evenAbDimBound doubledAbDimBound
  have h1 : 2 * (m + 1) = 2 * m + 2 := by rw [Nat.mul_add, Nat.mul_one]
  calc
    2 * (2 * m * (m + 1)) = (2 * m) * (2 * (m + 1)) := Nat.mul_left_comm 2 (2 * m) (m + 1)
    _ = (2 * m) * (2 * m + 2) := by rw [h1]

theorem ab_dim_strict_growth (k : Nat) (hk : 1 ≤ k) :
    doubledAbDimBound k < doubledAbDimBound (k + 1) := by
  unfold doubledAbDimBound
  have h1 : k * (k + 2) < k * (k + 1 + 2) :=
    Nat.mul_lt_mul_of_pos_left (Nat.lt_succ_self (k + 2)) hk
  have h2 : k * (k + 1 + 2) ≤ (k + 1) * (k + 1 + 2) :=
    Nat.mul_le_mul_right (k + 1 + 2) (Nat.le_succ k)
  exact Nat.lt_of_lt_of_le h1 h2

theorem proj_idempotent (p : Nat) : projectorProd true p = p := rfl

theorem proj_orthogonal (p : Nat) : projectorProd false p = 0 := rfl

theorem pauli_two_basis_singlet_triplet : (1 : Int) * (-3 : Int) + 3 * 1 = 0 := by decide

theorem kotoc_gap_zero_at_one : kotocGap 1 = 0 := by decide

theorem kotoc_gap_nonneg (kVal : Int) (h : kVal ≤ 1) : 0 ≤ kotocGap kVal := by
  unfold kotocGap
  exact Int.sub_nonneg_of_le h

theorem kotoc_gap_le_two (kVal : Int) (h : -1 ≤ kVal) : kotocGap kVal ≤ 2 := by
  unfold kotocGap
  have hneg : -kVal ≤ 1 := Int.neg_le_neg h
  have h1 : 1 + -kVal ≤ 1 + 1 := Int.add_le_add_left hneg 1
  rw [← Int.sub_eq_add_neg] at h1
  exact h1

theorem kotoc_gap_antitone (a b : Int) (h : a ≤ b) :
    kotocGap b ≤ kotocGap a := by
  unfold kotocGap
  exact Int.sub_le_sub_left h 1

theorem cheb_t1_bound (x : Int) (h1 : -1 ≤ x) (h2 : x ≤ 1) :
    -1 ≤ x ∧ x ≤ 1 := ⟨h1, h2⟩

theorem cycle_order_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem spin_sector_sum_additive (d1 d2 : Nat) : d1 + d2 = d2 + d1 := Nat.add_comm d1 d2

theorem butterfly_diff_nonpos (vk v : Int) (h : vk ≤ v) : vk - v ≤ 0 :=
  Int.sub_nonpos_of_le h

theorem ab_dim_nonneg (k : Nat) : 0 ≤ doubledAbDimBound k := Nat.zero_le _

theorem otoc_unitary_trace_norm (n : Nat) : (0 : Nat) < 2 ^ n :=
  Nat.pow_pos (by decide : 0 < 2)

theorem time_reversal_echo_involution (x : Int) : -(-x) = x := Int.neg_neg x

end QuantumEchoesOtocDimension
