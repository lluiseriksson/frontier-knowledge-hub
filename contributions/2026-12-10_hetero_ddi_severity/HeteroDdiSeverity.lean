namespace HeteroDdiSeverity

theorem tripartite_vertex_partition (nd nt nm : Nat) :
    nd + nt + nm = nm + nt + nd := by
  ac_rfl

theorem disjoint_union_lower (nd nt nm : Nat) :
    nd <= nd + nt + nm :=
  Nat.le_add_right nd nt |> fun h => Nat.le_trans h (Nat.le_add_right (nd + nt) nm)

theorem residual_skip_connection (e d : Int) :
    (e + d) - e = d := by
  rw [Int.add_comm e d, Int.add_sub_cancel]

theorem attention_logit_order (l1 l2 m : Int) (h : l1 <= l2) :
    l1 + m <= l2 + m :=
  Int.add_le_add_right h m

theorem bilinear_qkv_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem head_dim_positive (dk : Nat) :
    0 < dk + 1 :=
  Nat.succ_pos dk

theorem context_concat_dim (dt dd : Nat) :
    dt + dd = dd + dt :=
  Nat.add_comm dt dd

theorem severity_class_count_pos (k : Nat) :
    0 < k + 1 :=
  Nat.succ_pos k

theorem drug_pair_symmetry (d1 d2 : Nat) :
    d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem masked_attention_suppression (l m : Int) (hm : 0 <= m) :
    l - m <= l := by
  rw [Int.sub_eq_add_neg]
  have hn : -m <= 0 := Int.neg_nonpos_of_nonneg hm
  have hs := Int.add_le_add_left hn l
  rw [Int.add_zero] at hs
  exact hs

theorem normalized_alpha_complement (a1 a2 s : Int)
    (ha2 : 0 <= a2) (h : a1 + a2 = s) :
    a1 <= s := by
  have hle : a1 <= a1 + a2 := Int.le_add_of_nonneg_right ha2
  rw [h] at hle
  exact hle

theorem layer_depth_step (l : Nat) :
    l < l + 1 :=
  Nat.lt_succ_self l

theorem metabolite_subset_card (nm ntot : Nat) (h : nm <= ntot) :
    0 <= ntot - nm := by
  have _h := h
  exact Nat.zero_le (ntot - nm)

theorem message_passing_hop_sum (h1 h2 h3 : Nat) :
    (h1 + h2) + h3 = h1 + (h2 + h3) :=
  Nat.add_assoc h1 h2 h3

theorem node_type_shift (x b : Int) :
    (x + b) - b = x :=
  Int.add_sub_cancel x b

theorem interaction_margin_nonneg (s1 s2 : Int) (h : s1 <= s2) :
    0 <= s2 - s1 :=
  Int.sub_nonneg_of_le h

theorem hetero_edge_count_add (e1 e2 : Int) (h1 : 0 <= e1) (h2 : 0 <= e2) :
    0 <= e1 + e2 :=
  Int.add_nonneg h1 h2

theorem target_disease_projection : (1 : Nat) + 1 = 2 := rfl

theorem embedding_zero_delta (e : Int) :
    e + 0 = e :=
  Int.add_zero e

theorem residual_self_diff (e : Int) :
    e - e = 0 :=
  Int.sub_self e

end HeteroDdiSeverity
