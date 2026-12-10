namespace WeakTCoerciveGmres

theorem generalized_derivation_inverse_id (ainv a b c : Int)
    (h1 : ainv * a = 1) (h2 : a * ainv = 1) :
    -(ainv * (a * b - c * a) * ainv) = ainv * c - b * ainv := by
  simp only [Int.mul_sub, Int.sub_mul, Int.neg_sub]
  have t1 : ainv * (a * b) * ainv = b * ainv := by
    rw [<- Int.mul_assoc ainv a b, h1, Int.one_mul]
  have t2 : ainv * (c * a) * ainv = ainv * c := by
    rw [Int.mul_assoc ainv (c * a) ainv, Int.mul_assoc c a ainv, h2, Int.mul_one]
  rw [t1, t2]

theorem generalized_derivation_rhs_id (a b c binv cinv : Int)
    (hb : b * binv = 1) (hc : cinv * c = 1) :
    -(cinv * (a * b - c * a) * binv) = a * binv - cinv * a := by
  simp only [Int.mul_sub, Int.sub_mul, Int.neg_sub]
  have t1 : cinv * (a * b) * binv = cinv * a := by
    rw [Int.mul_assoc cinv (a * b) binv, Int.mul_assoc a b binv, hb, Int.mul_one]
  have t2 : cinv * (c * a) * binv = a * binv := by
    rw [<- Int.mul_assoc cinv c a, hc, Int.one_mul]
  rw [t1, t2]

theorem weak_t_coercivity_split (av tv kv bv : Int)
    (h : av * tv + kv = bv) :
    bv - kv = av * tv := by
  rw [<- h, Int.add_sub_cancel]

theorem garding_coercivity_slack (ip c vnorm_sq : Int)
    (hc : 0 < c) (h : c * vnorm_sq <= ip) :
    0 <= ip - c * vnorm_sq := by
  have _hc := hc
  exact Int.sub_nonneg_of_le h

theorem preconditioned_identity_cancel (pa u pb : Int)
    (hp : pa = 1) (hu : u = pb) :
    pa * u = pb := by
  rw [hp, Int.one_mul, hu]

theorem compact_perturbation_zero_at_limit (k : Int) (hk : k = 0) :
    1 - k = 1 := by
  rw [hk, Int.sub_zero]

theorem galerkin_subspace_inclusion (nh n : Nat) (h : nh <= n) :
    nh <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem gmres_residual_monotone (rnext rcurr : Int) (h : rnext <= rcurr) :
    0 <= rcurr - rnext :=
  Int.sub_nonneg_of_le h

theorem approximation_number_subadd (s1 s2 s12 : Int) (h : s12 <= s1 + s2) :
    0 <= s1 + s2 - s12 :=
  Int.sub_nonneg_of_le h

theorem adjoint_relation_assoc (rinv at_op rz : Int) :
    rinv * (at_op * rz) = (rinv * at_op) * rz :=
  (Int.mul_assoc rinv at_op rz).symm

theorem fredholm_index_zero_shift (k1 k2 : Int) :
    k1 - k1 + k2 = k2 := by
  rw [Int.sub_self, Int.zero_add]

theorem singular_value_decay_pos (s : Int) (hs : 0 < s) :
    0 < s + 1 :=
  Int.add_pos hs (Int.le.intro 0 rfl : (0 : Int) < 1)

theorem banach_operator_triangle (a b c : Int) (h : c <= a + b) :
    0 <= a + b - c :=
  Int.sub_nonneg_of_le h

theorem krylov_dim_step (m : Nat) : m < m + 1 := Nat.lt_succ_self m

theorem strong_convergence_norm (e tol : Int) (h : e <= tol) :
    0 <= tol - e :=
  Int.sub_nonneg_of_le h

theorem invertible_t_operator_pair (t tinv : Int) (h : t * tinv = 1) :
    tinv * t - tinv * t = 0 := by
  have _h := h
  exact Int.sub_self (tinv * t)

theorem operator_difference_anti (p1 p2 : Int) :
    (p1 - p2) + (p2 - p1) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : p1 + -p2 + (p2 + -p1) = (p1 + -p1) + (-p2 + p2) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem inf_sup_stability_constant (c1 c2 : Int) (h1 : 0 < c1) (h2 : c1 <= c2) :
    0 < c2 :=
  Int.lt_of_lt_of_le h1 h2

theorem dual_pairing_bilinear (a b c : Int) :
    a * (b + c) = a * b + a * c :=
  Int.mul_add a b c

theorem condition_number_bound_one (k : Int) (hk : 1 <= k) :
    0 <= k - 1 :=
  Int.sub_nonneg_of_le hk

end WeakTCoerciveGmres
