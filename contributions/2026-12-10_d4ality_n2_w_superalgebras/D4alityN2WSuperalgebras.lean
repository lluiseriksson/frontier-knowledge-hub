namespace D4alityN2WSuperalgebras

theorem eps_triality_sum_inv (e1 e2 e3 : Int) (h : e1 + e2 + e3 = 0) :
    -(e2 + e1) = e3 := by
  have ht := congrArg (fun x => x - (e1 + e2)) h
  have e0 : e1 + e2 + e3 - (e1 + e2) = e3 := by
    rw [Int.add_comm (e1 + e2) e3, Int.add_sub_cancel]
  have e1_s : (0 : Int) - (e1 + e2) = -(e2 + e1) := by
    rw [Int.zero_sub, Int.add_comm e1 e2]
  rw [e0, e1_s] at ht
  exact ht.symm

theorem dual_coxeter_ff_sum (k kDual hv : Int) (h : k + hv + (kDual + hv) = 0) :
    k + kDual + 2 * hv = 0 := by
  rw [Int.two_mul hv]
  have e : k + kDual + (hv + hv) = k + hv + (kDual + hv) := by ac_rfl
  rw [e, h]

theorem hook_partition_dim_sum (n m l : Int) (h : m <= n) :
    (n - m) + m + l = n + l := by
  have _g := h
  rw [Int.sub_add_cancel]

theorem triality_ratio_two_three_neg_five :
    (2 : Int) + 3 + (-5) = 0 := rfl

theorem s3_permutation_count_six : (3 : Nat) * 2 * 1 = 6 := rfl

theorem d4_triality_outer_aut_order : (2 : Nat) * 3 = 6 := rfl

theorem conformal_weight_half_step (k : Nat) (hk : 1 <= k) :
    1 <= k + 0 := by
  rw [Nat.add_zero]
  exact hk

theorem spectral_diff_zero_higher (d1 : Int) (h : d1 = 0) :
    d1 * d1 = 0 := by
  rw [h, Int.mul_zero]

theorem coset_commutant_level_shift (psi : Int) :
    (psi - 1) + 1 = psi :=
  Int.sub_add_cancel psi 1

theorem supertrace_ghost_pair_cancel (bc bg : Int) (h : bc + bg = 0) :
    bg + bc = 0 := by
  rw [Int.add_comm, h]

theorem sl_superrank_pos (n m : Int) (h : m < n) :
    0 < n - m :=
  Int.sub_pos_of_lt h

theorem brst_differential_square_zero (d : Int) (hd : d = 0) :
    d + d = 0 := by
  rw [hd, Int.add_zero]

theorem free_field_splitting_rank (r1 r2 : Nat) :
    r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem odd_endomorphism_degree (m : Int) (hm : 0 <= m) :
    0 <= 2 * m :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hm

theorem critical_level_zero_sum (k hv : Int) (h : k + hv = 0) :
    k = -hv := by
  have ht := congrArg (fun x => x - hv) h
  rw [Int.add_sub_cancel, Int.zero_sub] at ht
  exact ht

theorem generator_count_monotone (g1 g2 : Nat) (h : g1 <= g2) :
    g1 + 1 <= g2 + 1 :=
  Nat.add_le_add_right h 1

theorem n2_superconformal_charge_sign (c1 c2 : Int) (h : c1 = c2) :
    c1 - c2 = 0 := by
  rw [h, Int.sub_self]

theorem weyl_invariant_poly_deg (d1 d2 : Nat) :
    1 <= (d1 + 1) * (d2 + 1) :=
  Nat.mul_pos (Nat.succ_le_succ (Nat.zero_le d1)) (Nat.succ_le_succ (Nat.zero_le d2))

theorem y_algebra_branch_order (n1 n2 n3 : Nat) :
    n1 + n2 + n3 = n1 + (n2 + n3) :=
  Nat.add_assoc n1 n2 n3

theorem trivial_vacuum_weight : (0 : Int) * 2 = 0 := rfl

end D4alityN2WSuperalgebras
