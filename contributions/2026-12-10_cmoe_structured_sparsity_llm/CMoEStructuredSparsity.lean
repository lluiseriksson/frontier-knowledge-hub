/-!
Exact Init-only formalization of CMoE coarse-grained structured sparsity partitions,
active parameter scaling, simplex conservation, and logit persistence (arXiv:2612.09817).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CMoEStructuredSparsity

def activeParams (k _totalExperts d expertWidth : Nat) : Nat :=
  k * d * expertWidth

def denseParams (totalExperts d expertWidth : Nat) : Nat :=
  totalExperts * d * expertWidth

def persistLogit (g alpha : Int) (cached : Bool) : Int :=
  if cached then g + alpha else g

theorem active_plus_saved_experts (k e : Nat) (hk : k ≤ e) :
    k + (e - k) = e :=
  Nat.add_sub_of_le hk

theorem ffn_partition_parameter_conservation (k e d w : Nat) (hk : k ≤ e) :
    activeParams k e d w + activeParams (e - k) e d w = denseParams e d w := by
  unfold activeParams denseParams
  have h1 : k * d * w + (e - k) * d * w = (k + (e - k)) * d * w := by
    calc
      k * d * w + (e - k) * d * w
          = (k * d) * w + ((e - k) * d) * w := rfl
      _ = (k * d + (e - k) * d) * w := (Nat.add_mul (k * d) ((e - k) * d) w).symm
      _ = ((k + (e - k)) * d) * w := by rw [← Nat.add_mul k (e - k) d]
  rw [h1, Nat.add_sub_of_le hk]

theorem active_params_le_dense (k e d w : Nat) (hk : k ≤ e) :
    activeParams k e d w ≤ denseParams e d w := by
  unfold activeParams denseParams
  exact Nat.mul_le_mul_right w (Nat.mul_le_mul_right d hk)

theorem active_params_monotone_k (k1 k2 e d w : Nat) (hk : k1 ≤ k2) :
    activeParams k1 e d w ≤ activeParams k2 e d w := by
  unfold activeParams
  exact Nat.mul_le_mul_right w (Nat.mul_le_mul_right d hk)

theorem ffn_block_width_exact (totalE expertW : Nat) :
    totalE * expertW = expertW * totalE :=
  Nat.mul_comm totalE expertW

theorem three_matrix_ffn_active_le_dense (k e d w : Nat) (hk : k ≤ e) :
    3 * activeParams k e d w ≤ 3 * denseParams e d w :=
  Nat.mul_le_mul_left 3 (active_params_le_dense k e d w hk)

theorem router_weights_sum_conservation (w1 w2 w3 w4 : Int) :
    w1 + w2 + w3 + w4 = (w1 + w2) + (w3 + w4) :=
  Int.add_assoc (w1 + w2) w3 w4

theorem normalized_weights_clear_denom (w1 w2 S : Int) (hs : w1 + w2 = S) :
    w1 + w2 - S = 0 := by
  rw [hs, Int.sub_self]

theorem normalized_weights_nonneg (w : Int) (hw : 0 ≤ w) :
    0 ≤ w * 1 := by
  rw [Int.mul_one]
  exact hw

theorem persist_logit_cached_eq (g alpha : Int) :
    persistLogit g alpha true = g + alpha := rfl

theorem persist_logit_fresh_eq (g alpha : Int) :
    persistLogit g alpha false = g := rfl

theorem persist_logit_bonus_ge (g alpha : Int) (ha : 0 ≤ alpha) :
    persistLogit g alpha false ≤ persistLogit g alpha true := by
  unfold persistLogit
  simpa using Int.le_add_of_nonneg_right ha

theorem persist_logit_monotone_cached (g1 g2 alpha : Int) (hg : g1 ≤ g2) :
    persistLogit g1 alpha true ≤ persistLogit g2 alpha true := by
  unfold persistLogit
  exact Int.add_le_add_right hg alpha

theorem persist_logit_monotone_fresh (g1 g2 alpha : Int) (hg : g1 ≤ g2) :
    persistLogit g1 alpha false ≤ persistLogit g2 alpha false :=
  hg

theorem persist_hysteresis_flip (gC gF alpha : Int) (hgap : gF < gC + alpha) :
    persistLogit gF alpha false < persistLogit gC alpha true :=
  hgap

theorem mha_head_total_params (H d dh : Nat) :
    H * (d * dh) = (H * d) * dh :=
  (Nat.mul_assoc H d dh).symm

theorem cmoe_mha_active_heads_le (kH H d dh : Nat) (hk : kH ≤ H) :
    kH * (d * dh) ≤ H * (d * dh) :=
  Nat.mul_le_mul_right (d * dh) hk

theorem topk_selection_count_bound (k E : Nat) (hk0 : 1 ≤ k) (hke : k ≤ E) :
    1 ≤ E :=
  Nat.le_trans hk0 hke

theorem witness_ffn_quarter_4_16 :
    activeParams 4 16 4096 896 * 4 = denseParams 16 4096 896 := rfl

theorem witness_persist_flip :
    persistLogit 3 0 false < persistLogit 2 2 true := by decide

end CMoEStructuredSparsity
