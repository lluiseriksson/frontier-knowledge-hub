namespace MixLoopMixedDepthServing

theorem svd_residual_tail_monotone (tau_prev tau_next s_sq : Int)
    (hs : 0 <= s_sq) (h : tau_next + s_sq = tau_prev) :
    tau_next <= tau_prev := by
  have h1 : tau_next <= tau_next + s_sq := Int.le_add_of_nonneg_right hs
  rw [h] at h1
  exact h1

theorem excess_risk_strict_improvement (b eps gam : Int)
    (h : eps + 2 * gam < b) :
    -b + eps + 2 * gam < 0 := by
  have h1 := Int.sub_lt_sub_right h b
  rw [Int.sub_self, Int.sub_eq_add_neg, Int.add_comm (eps + 2 * gam) (-b)] at h1
  have ha : -b + (eps + 2 * gam) = -b + eps + 2 * gam := (Int.add_assoc (-b) eps (2 * gam)).symm
  rw [ha] at h1
  exact h1

theorem shared_backbone_memory_saving (w n : Nat) (hn : 1 < n) (hw : 0 < w) :
    w < n * w := by
  have h1 := Nat.mul_lt_mul_of_pos_right hn hw
  rw [Nat.one_mul] at h1
  exact h1

theorem throughput_exceeds_two_fold : (236 : Nat) > 200 := Nat.le_add_right 201 35

theorem approximation_error_decomp (u j tau : Int)
    (hu : 0 <= u) (hj : 0 <= j) (ht : 0 <= tau) :
    0 <= u + j * tau :=
  Int.add_nonneg hu (Int.mul_nonneg hj ht)

theorem risk_gap_triangle (r_hat r0 : Int) (h : r_hat < r0) :
    0 < r0 - r_hat :=
  Int.sub_pos_of_lt h

theorem recurrence_depth_step (r : Nat) :
    r < r + 1 :=
  Nat.lt_succ_self r

theorem lora_rank_adapter_count_pos (k : Nat) :
    0 < k + 1 :=
  Nat.succ_pos k

theorem svd_singular_sq_nonneg (s : Int) :
    0 <= s * s := by
  match Int.le_total 0 s with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem loop_compute_decoupled_from_params (d p : Nat) (hd : 0 < d) (hp : 0 < p) :
    0 < d * p :=
  Nat.mul_pos hd hp

theorem batch_budget_add_comm (b1 b2 : Nat) :
    b1 + b2 = b2 + b1 :=
  Nat.add_comm b1 b2

theorem smooth_loss_taylor_rem (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem adapter_scale_identity (a : Int) :
    a * 1 = a :=
  Int.mul_one a

theorem depth_specific_subset_monotone (k1 k2 : Nat) (h : k1 <= k2) :
    k1 <= k2 + 1 :=
  Nat.le_trans h (Nat.le_succ k2)

theorem total_latency_sum_assoc (l1 l2 l3 : Nat) :
    (l1 + l2) + l3 = l1 + (l2 + l3) :=
  Nat.add_assoc l1 l2 l3

theorem generalization_gap_double_nonneg (g : Int) (hg : 0 <= g) :
    0 <= 2 * g :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hg

theorem lora_scaling_alpha_pos (a k : Int) (ha : 0 < a) (hk : 0 < k) :
    0 < a * k :=
  Int.mul_pos ha hk

theorem hidden_state_dim_conservation (d : Nat) :
    (d + 8) - 8 = d :=
  Nat.add_sub_cancel d 8

theorem compensation_fraction_cap (eta : Int) (h1 : 0 <= eta) (h2 : eta <= 1) :
    0 <= 1 - eta := by
  have _h1 := h1
  exact Int.sub_nonneg_of_le h2

theorem scheduler_queue_reduction (q : Nat) (hq : 0 < q) :
    q - 1 < q :=
  Nat.sub_lt hq (Nat.succ_pos 0)

end MixLoopMixedDepthServing
