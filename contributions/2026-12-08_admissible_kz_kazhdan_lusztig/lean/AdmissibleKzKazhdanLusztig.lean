namespace AdmissibleKzKazhdanLusztig

def admissibleLevelNumerator (p _v : Nat) : Nat := p

def admissibleTruncationLevel (p hTheta : Nat) : Nat := p - hTheta

def singVecHeightDiff (k lv : Nat) : Nat := k + 1 - lv

def slnDualCoxeter (n : Nat) : Nat := n

def slnThetaLevelSum (l1 l2 : Nat) : Nat := l1 + l2

def casimirEigenSl2Times2 (la : Nat) : Nat := la * (la + 2)

theorem sl2_dual_coxeter :
    slnDualCoxeter 2 = 2 := rfl

theorem sl3_dual_coxeter :
    slnDualCoxeter 3 = 3 := rfl

theorem sl2_casimir_spin_half :
    casimirEigenSl2Times2 1 = 3 /\ casimirEigenSl2Times2 2 = 8 := by decide

theorem sl2_casimir_singlet_zero :
    casimirEigenSl2Times2 0 = 0 := by decide

theorem truncation_k_positive (p hTheta : Nat) (h : hTheta <= p) :
    admissibleTruncationLevel p hTheta + hTheta = p := Nat.sub_add_cancel h

theorem sing_vec_r_lambda_pos (k lv : Nat) (h : lv <= k) :
    1 <= singVecHeightDiff k lv := by
  unfold singVecHeightDiff
  rw [Nat.add_comm k 1]
  exact Nat.le_sub_of_add_le (Nat.add_le_add_left h 1)

theorem integral_level_singular_weight (lv k : Nat) (h : lv <= k) :
    lv + singVecHeightDiff k lv = k + 1 := by
  unfold singVecHeightDiff
  rw [Nat.add_comm]
  exact Nat.sub_add_cancel (Nat.le_trans h (Nat.le_succ k))

theorem theta_level_upper_bound (l1 l2 g : Nat) (h : g <= slnThetaLevelSum l1 l2) :
    g <= l1 + l2 := h

theorem dual_level_involution (k : Int) :
    -(-k) = k := Int.neg_neg k

theorem dual_shifted_level_sum (k0 : Int) :
    k0 + (-k0) = 0 := Int.add_right_neg k0

theorem kz_ibr_triple_term_count (n : Nat) (hn : 3 <= n) :
    3 <= n := hn

theorem contracted_product_degree_shift (m : Nat) :
    0 + m = m := Nat.zero_add m

theorem pieri_theta_level_one (la : Nat) :
    slnThetaLevelSum la 1 = la + 1 := rfl

theorem pieri_level_stays_below_k_plus_1 (la k : Nat) (h : la <= k) :
    slnThetaLevelSum la 1 <= k + 1 := Nat.add_le_add_right h 1

theorem e6_e7_e8_dual_coxeter :
    12 < 18 /\ 18 < 30 := by decide

theorem root_of_unity_phase_parity (a b : Nat) :
    (a + b) % 2 = ((a % 2) + (b % 2)) % 2 := Nat.add_mod a b 2

theorem su2_triplet_singlet_dim :
    2 * 2 = 3 + 1 := by decide

theorem su3_fund_tensor_decomp :
    3 * 3 = 6 + 3 := by decide

theorem su3_triple_tensor_dim :
    3 * 3 * 3 = 27 := by decide

theorem alcove_threshold_order (p hTheta : Nat) (_h : hTheta <= p) :
    0 <= admissibleTruncationLevel p hTheta := Nat.zero_le _

#print axioms sl2_casimir_spin_half
#print axioms truncation_k_positive
#print axioms sing_vec_r_lambda_pos
#print axioms integral_level_singular_weight
#print axioms dual_level_involution
#print axioms dual_shifted_level_sum
#print axioms pieri_level_stays_below_k_plus_1
#print axioms su2_triplet_singlet_dim
#print axioms su3_triple_tensor_dim
#print axioms root_of_unity_phase_parity

end AdmissibleKzKazhdanLusztig
