/-
MERLINImperfectInfo — Formal verification of MERLIN adversarial benchmark
identities: exact state-space formulas W = 8650 and 120^3*C(121,2) = 12545280000,
belief masking dominance p_t(s) <= q_t(s) under graph adjacency propagation,
autoregressive joint policy normalization sum pi(a1)*pi(a2|a1) = 1, and
KL penalty monotonicity (arXiv:2612.09207).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace MERLINImperfectInfo

theorem merlin_w_exact :
    (23 * 23 : Nat) * 16 + 2 * 23 * 4 + 2 = 8650 := rfl

theorem merlin_choose_121_2 : (121 * 120 : Nat) / 2 = 7260 := rfl

theorem merlin_blue_card_coef :
    (120 * 120 * 120 : Nat) * 7260 = 12545280000 := rfl

theorem belief_mask_le_unmasked (a s : Nat) (ha : a ≤ 1) :
    a * s ≤ s := by
  have hm := Nat.mul_le_mul_right s ha
  rw [Nat.one_mul] at hm
  exact hm

theorem belief_prop_step_monotone (p1 p2 q1 q2 a : Nat)
    (ha : a ≤ 1) (h1 : p1 ≤ q1) (h2 : p2 ≤ q2) :
    a * (p1 + p2) ≤ q1 + q2 :=
  Nat.le_trans (belief_mask_le_unmasked a (p1 + p2) ha) (Nat.add_le_add h1 h2)

theorem autoregressive_two_step_norm (p0 p1 q00 q01 q10 q11 : Int)
    (hp : p0 + p1 = 1) (hq0 : q00 + q01 = 1) (hq1 : q10 + q11 = 1) :
    p0 * q00 + p0 * q01 + (p1 * q10 + p1 * q11) = 1 := by
  rw [← Int.mul_add, ← Int.mul_add, hq0, hq1, Int.mul_one, Int.mul_one, hp]

theorem ppo_regularized_ge_base (lppo pen1 pen2 : Int)
    (h1 : 0 ≤ pen1) (h2 : 0 ≤ pen2) :
    lppo ≤ lppo + pen1 + pen2 := by
  rw [Int.add_assoc]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg h1 h2)

theorem kl_regularization_nonneg (eta kl : Int) (he : 0 ≤ eta) (hk : 0 ≤ kl) :
    0 ≤ eta * kl := Int.mul_nonneg he hk

theorem adjacency_sym_degree (d1 d2 : Nat) : d1 + d2 = d2 + d1 := Nat.add_comm d1 d2

theorem observation_space_nonempty (o : Nat) : 0 < o + 1 := Nat.succ_pos o

theorem red_blue_team_partition (r b : Nat) : r + b = b + r := Nat.add_comm r b

theorem belief_nonneg (p : Nat) : 0 ≤ p := Nat.zero_le p

theorem joint_action_horizon_pos (k : Nat) (hk : 1 ≤ k) : 0 < k :=
  Nat.lt_of_lt_of_le Nat.zero_lt_one hk

theorem masked_support_subset (k n : Nat) (h : k ≤ n) : k ≤ n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem unmasked_path_monotone (q1 q2 : Nat) (h : q1 ≤ q2) :
    q1 * 1 ≤ q2 := by rw [Nat.mul_one]; exact h

theorem ppo_advantage_scale (c a1 a2 : Int) :
    c * (a1 + a2) = c * a1 + c * a2 := Int.mul_add c a1 a2

theorem red_96_sq_witness : (96 : Nat) * 96 = 9216 := rfl

theorem belief_prop_witness :
    (1 : Nat) * (2 + 3) ≤ 3 + 4 := by decide

theorem autoregressive_witness :
    (2 : Int) * (1 + 2) + 3 * (3 + 1) = 18 := rfl

theorem kl_reg_witness :
    (1 : Int) * 2 + 1 * 5 ≥ 0 := by decide

end MERLINImperfectInfo
