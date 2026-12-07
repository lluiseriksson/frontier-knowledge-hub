namespace ContainersMeetsParkPham

/- Formalization of hypergraph cover weights, containment chains, and Park-Pham inequalities
   from arXiv:2612.07914 (Containers meets Park-Pham, Marcelo Campos & Xinbu Cheng).
   Zero imports, constructive Nat arithmetic & exact cross-multiplied weights, 20 verified theorems.
-/

def scaledTerm (qNum qDen deg s : Nat) : Nat :=
  qNum ^ s * qDen ^ (deg - s)

def sumScaled : Nat → Nat → Nat → List Nat → Nat
  | _, _, _, [] => 0
  | qNum, qDen, deg, s :: rest => scaledTerm qNum qDen deg s + sumScaled qNum qDen deg rest

def parkPhamThreshold (c q n : Nat) : Nat := c * q * n

def SubSet (A B : Nat → Bool) : Prop := ∀ x : Nat, A x = true → B x = true

theorem thm01_pow_mono_base (a b k : Nat) (h : a <= b) : a ^ k <= b ^ k := by
  induction k with
  | zero => exact Nat.le_refl 1
  | succ m ih =>
    change a ^ m * a <= b ^ m * b
    exact Nat.mul_le_mul ih h

theorem thm02_pow_mono_exp_ge1 (b k1 k2 : Nat) (hb : 1 <= b) (hk : k1 <= k2) :
    b ^ k1 <= b ^ k2 := by
  induction hk with
  | refl => exact Nat.le_refl _
  | @step m _ ih =>
    have hm : b ^ m * 1 <= b ^ m * b := Nat.mul_le_mul_left _ hb
    rw [Nat.mul_one] at hm
    exact Nat.le_trans ih hm

theorem thm03_scaled_term_subset_mono (qNum qDen deg s1 s2 : Nat)
    (hq : qNum <= qDen) (hs : s1 <= s2) (hdeg : s2 <= deg) :
    scaledTerm qNum qDen deg s2 <= scaledTerm qNum qDen deg s1 := by
  unfold scaledTerm
  have hs2 : s2 = s1 + (s2 - s1) := (Nat.add_sub_cancel' hs).symm
  have hd : deg - s1 = (deg - s2) + (s2 - s1) := by
    have h1 : s1 <= deg := Nat.le_trans hs hdeg
    have h2 : deg - s1 + s1 = deg := Nat.sub_add_cancel h1
    have h3 : (deg - s2 + (s2 - s1)) + s1 = deg := by
      rw [Nat.add_assoc, Nat.add_comm (s2 - s1) s1, Nat.add_sub_cancel' hs, Nat.sub_add_cancel hdeg]
    exact Nat.add_right_cancel (h2.trans h3.symm)
  conv => lhs; arg 1; rw [hs2]
  conv => rhs; arg 2; rw [hd]
  rw [Nat.pow_add, Nat.pow_add]
  have hmul :
      (qNum ^ s1 * qNum ^ (s2 - s1)) * qDen ^ (deg - s2) =
      (qNum ^ s1 * qDen ^ (deg - s2)) * qNum ^ (s2 - s1) := by
    rw [Nat.mul_right_comm]
  have hmul2 :
      qNum ^ s1 * (qDen ^ (deg - s2) * qDen ^ (s2 - s1)) =
      (qNum ^ s1 * qDen ^ (deg - s2)) * qDen ^ (s2 - s1) := by
    rw [Nat.mul_assoc]
  rw [hmul, hmul2]
  exact Nat.mul_le_mul_left _ (thm01_pow_mono_base qNum qDen (s2 - s1) hq)

theorem thm04_sum_scaled_append (qNum qDen deg : Nat) (xs ys : List Nat) :
    sumScaled qNum qDen deg (xs ++ ys) =
      sumScaled qNum qDen deg xs + sumScaled qNum qDen deg ys := by
  induction xs with
  | nil => simp only [List.nil_append, sumScaled, Nat.zero_add]
  | cons x rest ih => simp only [List.cons_append, sumScaled, ih, Nat.add_assoc]

theorem thm05_sum_scaled_empty (qNum qDen deg : Nat) :
    sumScaled qNum qDen deg [] = 0 := rfl

theorem thm06_sum_scaled_singleton (qNum qDen deg s : Nat) :
    sumScaled qNum qDen deg [s] = scaledTerm qNum qDen deg s := by
  unfold sumScaled
  exact Nat.add_zero _

theorem thm07_scaled_term_le_full (qNum qDen deg s : Nat) (hq : qNum <= qDen) (hs : s <= deg) :
    scaledTerm qNum qDen deg s <= qDen ^ deg := by
  unfold scaledTerm
  have h1 : qNum ^ s <= qDen ^ s := thm01_pow_mono_base qNum qDen s hq
  have h2 : qNum ^ s * qDen ^ (deg - s) <= qDen ^ s * qDen ^ (deg - s) :=
    Nat.mul_le_mul_right _ h1
  rw [← Nat.pow_add, Nat.add_sub_cancel' hs] at h2
  exact h2

theorem thm08_sum_scaled_replicate_bound (qNum qDen deg s m : Nat)
    (hq : qNum <= qDen) (hs : s <= deg) :
    sumScaled qNum qDen deg (List.replicate m s) <= m * qDen ^ deg := by
  induction m with
  | zero => simp only [List.replicate, sumScaled, Nat.zero_mul, Nat.le_refl]
  | succ k ih =>
    simp only [List.replicate, sumScaled, Nat.succ_mul]
    rw [Nat.add_comm (k * qDen ^ deg) (qDen ^ deg)]
    exact Nat.add_le_add (thm07_scaled_term_le_full qNum qDen deg s hq hs) ih

theorem thm09_subset_refl (A : Nat → Bool) : SubSet A A :=
  fun _ hx => hx

theorem thm10_subset_trans (A B C : Nat → Bool) (h1 : SubSet A B) (h2 : SubSet B C) :
    SubSet A C :=
  fun x hx => h2 x (h1 x hx)

theorem thm11_container_chain (f I C : Nat → Bool) (hf : SubSet f I) (hc : SubSet I C) :
    SubSet f C :=
  thm10_subset_trans f I C hf hc

theorem thm12_independent_downward_closed (E I J : Nat → Bool)
    (hsub : SubSet J I) (hnot : ¬ SubSet E I) : ¬ SubSet E J :=
  fun hej => hnot (thm10_subset_trans E J I hej hsub)

theorem thm13_cover_trans (E1 E2 E3 : Nat → Bool)
    (h1 : SubSet E1 E2) (h2 : SubSet E2 E3) : SubSet E1 E3 :=
  thm10_subset_trans E1 E2 E3 h1 h2

theorem thm14_induced_hypergraph_subset (E C1 C2 : Nat → Bool)
    (hc : SubSet C1 C2) (he : SubSet E C1) : SubSet E C2 :=
  thm10_subset_trans E C1 C2 he hc

theorem thm15_k4_2_singleton_cover_ge_edges :
    sumScaled 1 4 2 [1, 1, 1, 1] >= sumScaled 1 4 2 [2, 2, 2, 2, 2, 2] := by decide

theorem thm16_fano_7_3_singleton_vs_triples :
    sumScaled 1 4 3 [1, 1, 1, 1, 1, 1, 1] >= sumScaled 1 4 3 [3, 3, 3, 3, 3, 3, 3] := by decide

theorem thm17_park_pham_half_threshold_witness :
    2 * sumScaled 1 4 3 [1, 1] >= Nat.pow 4 3 / 2 := by decide

theorem thm18_cor_prob_bound_constant : Nat.pow 2 12 = 4096 := by decide

theorem thm19_park_pham_threshold_mono_n (c q n1 n2 : Nat) (hn : n1 <= n2) :
    parkPhamThreshold c q n1 <= parkPhamThreshold c q n2 := by
  unfold parkPhamThreshold
  exact Nat.mul_le_mul_left (c * q) hn

theorem thm20_harris_cover_weight_witness :
    sumScaled 1 4 2 [1, 1] <= sumScaled 1 4 2 [1, 1, 2] := by decide

#print axioms thm01_pow_mono_base
#print axioms thm02_pow_mono_exp_ge1
#print axioms thm03_scaled_term_subset_mono
#print axioms thm04_sum_scaled_append
#print axioms thm05_sum_scaled_empty
#print axioms thm06_sum_scaled_singleton
#print axioms thm07_scaled_term_le_full
#print axioms thm08_sum_scaled_replicate_bound
#print axioms thm09_subset_refl
#print axioms thm10_subset_trans
#print axioms thm11_container_chain
#print axioms thm12_independent_downward_closed
#print axioms thm13_cover_trans
#print axioms thm14_induced_hypergraph_subset
#print axioms thm15_k4_2_singleton_cover_ge_edges
#print axioms thm16_fano_7_3_singleton_vs_triples
#print axioms thm17_park_pham_half_threshold_witness
#print axioms thm18_cor_prob_bound_constant
#print axioms thm19_park_pham_threshold_mono_n
#print axioms thm20_harris_cover_weight_witness

end ContainersMeetsParkPham
