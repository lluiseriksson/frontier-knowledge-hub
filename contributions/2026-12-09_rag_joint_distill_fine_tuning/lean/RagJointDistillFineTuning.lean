/-
  arXiv:2612.10638 — Student-Aware Distillation for Retrieval-Augmented Generation via Joint Fine-Tuning
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace RagJointDistillFineTuning

def convexMix (a u v : Int) : Int := a * u + (1 - a) * v
def jointLoss (lg ld lam : Int) : Int := lg + lam * ld
def margSum (w1 p1 w2 p2 : Int) : Int := w1 * p1 + w2 * p2

theorem convex_mix_at_zero (u v : Int) : convexMix 0 u v = v := by
  unfold convexMix
  rw [Int.zero_mul u, Int.sub_zero, Int.one_mul v, Int.zero_add]

theorem convex_mix_at_one (u v : Int) : convexMix 1 u v = u := by
  unfold convexMix
  rw [Int.one_mul u, Int.sub_self (1 : Int), Int.zero_mul v, Int.add_zero]

theorem convex_mix_diff (a u v : Int) : convexMix a u v - v = a * (u - v) := by
  unfold convexMix
  rw [Int.sub_mul 1 a v, Int.one_mul v, Int.mul_sub a u v]
  have hs1 : (v - a * v) = v + -(a * v) := Int.sub_eq_add_neg
  have hs2 : a * u - a * v = a * u + -(a * v) := Int.sub_eq_add_neg
  rw [hs1, hs2, Int.add_comm v (-(a * v)), ← Int.add_assoc (a * u) (-(a * v)) v, Int.add_sub_cancel]

theorem convex_mix_ge_right {a u v : Int} (ha : 0 <= a) (huv : v <= u) :
    v <= convexMix a u v := by
  have hd := Int.mul_nonneg ha (Int.sub_nonneg.mpr huv)
  rw [← convex_mix_diff a u v] at hd
  exact Int.sub_nonneg.mp hd

theorem convex_mix_le_left {a u v : Int} (ha1 : a <= 1) (huv : v <= u) :
    convexMix a u v <= u := by
  have hd : 0 <= (1 - a) * (u - v) := Int.mul_nonneg (Int.sub_nonneg.mpr ha1) (Int.sub_nonneg.mpr huv)
  have hid : u - convexMix a u v = (1 - a) * (u - v) := by
    unfold convexMix
    rw [Int.sub_mul 1 a v, Int.one_mul v, Int.sub_mul 1 a (u - v), Int.one_mul (u - v)]
    rw [Int.mul_sub a u v]
    have s1 : v - a * v = v + -(a * v) := Int.sub_eq_add_neg
    have s2 : u - (a * u + (v + -(a * v))) = u + -(a * u + (v + -(a * v))) := Int.sub_eq_add_neg
    have s3 : u - v = u + -v := Int.sub_eq_add_neg
    have s4 : a * u - a * v = a * u + -(a * v) := Int.sub_eq_add_neg
    have s5 : (u - v) - (a * u - a * v) = (u - v) + -(a * u - a * v) := Int.sub_eq_add_neg
    rw [s1, s2, s5, s3, s4, Int.neg_add, Int.neg_add, Int.neg_add, Int.neg_neg]
    rw [Int.add_comm (-v) (a * v), ← Int.add_assoc u (-(a * u)) (a * v + -v)]
    rw [Int.add_comm (a * v) (-v), Int.add_assoc u (-(a * u)) (-v + a * v)]
    rw [← Int.add_assoc (-(a * u)) (-v) (a * v), Int.add_comm (-(a * u)) (-v)]
    rw [Int.add_assoc (-v) (-(a * u)) (a * v)]
    exact (Int.add_assoc u (-v) (-(a * u) + a * v)).symm
  rw [← hid] at hd
  exact Int.sub_nonneg.mp hd

theorem joint_loss_nonneg {lg ld lam : Int} (hg : 0 <= lg) (hd : 0 <= ld) (hl : 0 <= lam) :
    0 <= jointLoss lg ld lam := by
  unfold jointLoss
  exact Int.add_nonneg hg (Int.mul_nonneg hl hd)

theorem joint_loss_ge_gen {lg ld lam : Int} (hd : 0 <= ld) (hl : 0 <= lam) :
    lg <= jointLoss lg ld lam := by
  unfold jointLoss
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hl hd)

theorem joint_loss_monotone_lam {lg ld l1 l2 : Int} (hd : 0 <= ld) (hl : l1 <= l2) :
    jointLoss lg ld l1 <= jointLoss lg ld l2 := by
  unfold jointLoss
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hl hd) lg

theorem joint_loss_zero_lam (lg ld : Int) : jointLoss lg ld 0 = lg := by
  unfold jointLoss
  rw [Int.zero_mul ld, Int.add_zero]

theorem marg_sum_monotone_p {w1 w2 p1 p1' p2 p2' : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hp1 : p1 <= p1') (hp2 : p2 <= p2') :
    margSum w1 p1 w2 p2 <= margSum w1 p1' w2 p2' := by
  unfold margSum
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hp1 hw1) (Int.mul_le_mul_of_nonneg_left hp2 hw2)

theorem marg_sum_zero_weights (p1 p2 : Int) : margSum 0 p1 0 p2 = 0 := by
  unfold margSum
  rw [Int.zero_mul p1, Int.zero_mul p2, Int.add_zero]

theorem doc_mass_prefix_monotone {cur nxt : Int} (hn : 0 <= nxt) :
    cur <= cur + nxt := Int.le_add_of_nonneg_right hn

theorem retriever_score_gap {sTop sRest : Int} (h : sRest <= sTop) :
    0 <= sTop - sRest := Int.sub_nonneg.mpr h

theorem student_teacher_temp_pos {t : Int} (ht : 1 <= t) : 0 < t :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht

theorem kl_anchor_nonneg {k : Int} (hk : 0 <= k) : 0 <= k * k := by
  exact Int.mul_nonneg hk hk

theorem distill_weight_comp_nonneg {a : Int} (ha : a <= 1) : 0 <= 1 - a :=
  Int.sub_nonneg.mpr ha

theorem top_k_budget_monotone {k1 k2 d : Int} (hk : k1 <= k2) (hd : 0 <= d) :
    k1 * d <= k2 * d := Int.mul_le_mul_of_nonneg_right hk hd

theorem rag_logit_shift (l1 l2 b : Int) : (l1 + b) - (l2 + b) = l1 - l2 := by
  have ha : (l1 + b) - (l2 + b) = (l1 + b) + -(l2 + b) := Int.sub_eq_add_neg
  have hb : l1 - l2 = l1 + -l2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc l1 b (-l2 + -b)]
  rw [Int.add_comm (-l2) (-b), ← Int.add_assoc b (-b) (-l2), Int.add_right_neg, Int.zero_add]

theorem query_emb_dot_symm (q d : Int) : q * d = d * q := Int.mul_comm q d

theorem rag_distill_chain {e1 e2 tau : Int} (h1 : e1 <= e2) (h2 : e2 <= tau) :
    e1 <= tau := Int.le_trans h1 h2

end RagJointDistillFineTuning
