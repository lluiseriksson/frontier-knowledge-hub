namespace MoeJvpUncertainty

theorem silu_jvp_dual_product (q s sPrime dq u du w2 : Int) :
    ((s + q * sPrime) * dq * u + (q * s) * du) * w2 =
      ((dq * s + q * (sPrime * dq)) * u + (q * s) * du) * w2 := by
  have e1 : (s + q * sPrime) * dq = dq * s + q * (sPrime * dq) := by
    rw [Int.add_mul, Int.mul_comm s dq, Int.mul_assoc q sPrime dq]
  rw [e1]

theorem bilayer_jvp_linear_scale (c j : Int) :
    (c * j) * (c * j) = (c * c) * (j * j) := by
  ac_rfl

theorem jensen_symmetric_gap_nonneg (g1 g2 f1 f2 : Int)
    (hg1 : 0 <= g1) (hg2 : 0 <= g2) :
    0 <= g1 * g2 * ((f1 - f2) * (f1 - f2)) := by
  have hsq : 0 <= (f1 - f2) * (f1 - f2) := by
    match Int.le_total 0 (f1 - f2) with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -(f1 - f2) := by
        have ht := Int.add_le_add_right h (-(f1 - f2))
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-(f1 - f2)) * (-(f1 - f2)) = (f1 - f2) * (f1 - f2) := by
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg (Int.mul_nonneg hg1 hg2) hsq

theorem jvp_chain_rule_dist (a b w : Int) :
    (a + b) * w = a * w + b * w :=
  Int.add_mul a b w

theorem router_simplex_nonneg (g : Int) (h : 0 <= g) :
    0 <= g * g :=
  Int.mul_nonneg h h

theorem top_m_contains_top_k (k m e : Nat) (hkm : k <= m) (hme : m <= e) :
    k <= e :=
  Nat.le_trans hkm hme

theorem softmax_weight_scale_cancel (w1 w2 : Int) (h : w1 = w2) :
    w1 - w2 = 0 := by
  rw [h, Int.sub_self]

theorem expert_entropy_term_nonneg (h : Int) (hh : 0 <= h) :
    0 <= h + 0 := by
  rw [Int.add_zero]
  exact hh

theorem embedding_dim_positive (d : Int) (hd : 1 <= d) :
    0 < d :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hd

theorem residual_norm_sq_add (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

theorem gate_derivative_complement (s : Int) (hs1 : 0 <= s) (hs2 : s <= 1) :
    0 <= s * (1 - s) :=
  Int.mul_nonneg hs1 (Int.sub_nonneg_of_le hs2)

theorem calibration_margin_nonneg (u1 u2 : Int) (h : u1 <= u2) :
    0 <= u2 - u1 :=
  Int.sub_nonneg_of_le h

theorem batch_routing_count_mul (b t : Nat) (hb : 1 <= b) (ht : 1 <= t) :
    1 <= b * t :=
  Nat.mul_pos hb ht

theorem temperature_pos_scale (tau : Int) (h : 1 <= tau) :
    0 < tau :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h

theorem logit_shift_difference (z1 z2 c : Int) :
    (z1 + c) - (z2 + c) = z1 - z2 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : z1 + c + (-z2 + -c) = (z1 + -z2) + (c + -c) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem intrinsic_variance_symm (v1 v2 : Int) :
    v1 + v2 = v2 + v1 :=
  Int.add_comm v1 v2

theorem uniform_weight_eight_sum : (4 : Nat) + 2 + 1 + 1 = 8 := rfl

theorem affine_gate_projection_zero (x : Int) :
    x * 0 = 0 :=
  Int.mul_zero x

theorem active_experts_ge_one (k : Int) (hk : 1 <= k) :
    1 <= k + 0 := by
  rw [Int.add_zero]
  exact hk

theorem trivial_zero_perturbation : (0 : Int) * 1 = 0 := rfl

end MoeJvpUncertainty
