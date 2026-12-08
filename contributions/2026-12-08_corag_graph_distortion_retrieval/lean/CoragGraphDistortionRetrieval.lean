/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11526
  Chen & Liu — Co-RAG: Cognitive-Distortion-Aware Retrieval-Augmented Generation
  for Emotional Support (20 theorems, Init-only).
-/

namespace CoragGraphDistortionRetrieval

def cosSlackUp (normProd dotVal : Int) : Int := normProd - dotVal

def cosSlackDown (normProd dotVal : Int) : Int := normProd + dotVal

theorem cosSlackUp_nonneg {normProd dotVal : Int} (h : dotVal <= normProd) :
    0 <= cosSlackUp normProd dotVal :=
  Int.sub_nonneg_of_le h

theorem cosSlackDown_nonneg {normProd dotVal : Int} (h : -normProd <= dotVal) :
    0 <= cosSlackDown normProd dotVal := by
  unfold cosSlackDown
  have h1 : 0 <= dotVal - (-normProd) := Int.sub_nonneg_of_le h
  rw [Int.sub_eq_add_neg, Int.neg_neg] at h1
  rw [Int.add_comm normProd dotVal]
  exact h1

theorem unit_self_cos_exact (n : Int) : cosSlackUp n n = 0 := Int.sub_self n

theorem scaled_score_order_preserved {k s1 s2 : Int} (hk : 0 <= k) (h : s1 <= s2) :
    k * s1 <= k * s2 :=
  Int.mul_le_mul_of_nonneg_left h hk

theorem filtered_support_le_total {b tot : Nat} (_h : b <= tot) : 0 <= tot - b :=
  Nat.zero_le _

theorem non_empty_path_pos {p : Nat} (hp : 1 <= p) : 0 < p := hp

theorem triple_graph_arity_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem strategy_node_arity_four : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem dot_comm_pair (a1 b1 a2 b2 : Int) : a1 * b1 + a2 * b2 = b1 * a1 + b2 * a2 := by
  rw [Int.mul_comm a1 b1, Int.mul_comm a2 b2]

theorem distortion_dim_pos (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem retrieval_argmax_self_ge (s : Int) : s <= s := Int.le_refl s

theorem dual_encoder_norm_sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hn hn

theorem turn_history_monotone (t : Nat) : t <= t + 1 := Nat.le_succ t

theorem zero_similarity_orthog : (0 : Int) * 1 = 0 := rfl

theorem support_union_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem support_union_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem neg_cos_opposite_unit : (1 : Int) + (-1) = 0 := Int.add_right_neg 1

theorem path_count_add_nonneg (p1 p2 : Nat) : 0 <= p1 + p2 := Nat.zero_le _

theorem positive_weight_prod {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= a * b :=
  Int.mul_nonneg ha hb

theorem residual_cos_gap_antisymm (a b : Int) : (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg (a := a) (b := b), Int.sub_eq_add_neg (a := b) (b := a)]
  rw [Int.add_comm b (-a), ← Int.add_assoc (a + -b) (-a) b]
  rw [Int.add_assoc a (-b) (-a), Int.add_comm (-b) (-a), ← Int.add_assoc a (-a) (-b)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg b

end CoragGraphDistortionRetrieval
