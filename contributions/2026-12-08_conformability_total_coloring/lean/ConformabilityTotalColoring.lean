namespace ConformabilityTotalColoring

def deficiency (Delta n e2 : Nat) : Nat := Delta * n - e2

def pairsCount (n k : Nat) : Nat := n - k

def singletonsCount (n k : Nat) : Nat := 2 * k - n

def totalColorBound (Delta : Nat) : Nat := Delta + 2

def walk3LowerBound (delta n : Nat) : Nat := delta * (2 * delta - n)

def walkLossBound (l uSize deltaD n : Nat) : Nat :=
  ((l - 1) * uSize + l * deltaD) * (n ^ (l - 2))

theorem behzad_vizing_two_above_delta (Delta : Nat) :
    Delta + 2 = totalColorBound Delta := rfl

theorem pairs_plus_singletons_sum (n k : Nat) (h1 : k <= n) (h2 : n <= 2 * k) :
    2 * pairsCount n k + singletonsCount n k = n := by
  unfold pairsCount singletonsCount
  have hp : 2 * (n - k) = 2 * n - 2 * k := Nat.mul_sub_left_distrib 2 n k
  have hk2 : 2 * k <= 2 * n := Nat.mul_le_mul_left 2 h1
  rw [hp]
  have heq : (2 * n - 2 * k) + (2 * k - n) + n = n + n := by
    calc
      (2 * n - 2 * k) + (2 * k - n) + n
          = (2 * n - 2 * k) + ((2 * k - n) + n) := Nat.add_assoc _ _ _
      _ = (2 * n - 2 * k) + 2 * k := by rw [Nat.sub_add_cancel h2]
      _ = 2 * n := Nat.sub_add_cancel hk2
      _ = n + n := Nat.two_mul n
  exact Nat.add_right_cancel heq

theorem pairs_and_singletons_total_classes (n k : Nat) (h1 : k <= n) (h2 : n <= 2 * k) :
    pairsCount n k + singletonsCount n k = k := by
  unfold pairsCount singletonsCount
  have heq : (n - k) + (2 * k - n) + n = k + n := by
    calc
      (n - k) + (2 * k - n) + n
          = (n - k) + ((2 * k - n) + n) := Nat.add_assoc _ _ _
      _ = (n - k) + 2 * k := by rw [Nat.sub_add_cancel h2]
      _ = (n - k) + (k + k) := by rw [Nat.two_mul k]
      _ = ((n - k) + k) + k := by rw [← Nat.add_assoc]
      _ = n + k := by rw [Nat.sub_add_cancel h1]
      _ = k + n := Nat.add_comm n k
  exact Nat.add_right_cancel heq

theorem deficiency_parity_mod_2 (Delta n e : Nat) (h : 2 * e <= Delta * n) :
    deficiency Delta n (2 * e) % 2 = (Delta * n) % 2 := by
  unfold deficiency
  have hs : Delta * n - 2 * e + 2 * e = Delta * n := Nat.sub_add_cancel h
  have hmod := congrArg (fun x => x % 2) hs
  rw [Nat.add_mul_mod_self_left] at hmod
  exact hmod

theorem parity_lemma_gt_implies_ge_plus_2 (p d : Nat) (hp : d < p) (hpar : p % 2 = d % 2) :
    d + 2 <= p := by
  have hd1 : d + 1 <= p := hp
  cases Nat.lt_or_ge p (d + 2) with
  | inl hlt =>
    -- p < d + 2 and d + 1 <= p forces p = d + 1, contradicting parity!
    have heq : p = d + 1 := Nat.le_antisymm (Nat.le_of_lt_succ hlt) hd1
    rw [heq] at hpar
    have hc : (d + 1) % 2 ≠ d % 2 := by
      have hm : (d + 1) % 2 = (d % 2 + 1) % 2 := by
        rw [Nat.add_mod]
      rw [hm]
      cases Nat.mod_two_eq_zero_or_one d with
      | inl h0 => rw [h0]; decide
      | inr h1 => rw [h1]; decide
    exact absurd hpar hc
  | inr hge => exact hge

theorem lemma_padding_order_exact (Delta : Nat) (hD : 1 <= Delta) :
    2 * Delta - 1 + 1 = 2 * Delta + 0 := by
  have h1 : 1 <= 2 * Delta := Nat.le_trans hD (Nat.le_mul_of_pos_left Delta (by decide : 0 < 2))
  rw [Nat.add_zero (2 * Delta)]
  exact Nat.sub_add_cancel h1

theorem c4_type2_deficiency :
    deficiency 2 4 (2 * 4) = 0 := by decide

theorem k33_type2_deficiency :
    deficiency 3 6 (2 * 9) = 0 := by decide

theorem sub_k5_vertices_edges :
    deficiency 4 6 (2 * 11) = 2 := by decide

theorem walk3_min_example_7_4 :
    walk3LowerBound 4 7 = 4 := by decide

theorem walk3_min_example_8_5 :
    walk3LowerBound 5 8 = 10 := by decide

theorem walk_loss_l3_example :
    walkLossBound 3 1 1 7 = 35 := by decide

theorem cor_total_padding_order (Delta : Nat) :
    (2 * Delta + 1) = 2 * (Delta + 1) - 1 := by
  rw [Nat.mul_add, Nat.mul_one]
  rfl

theorem pairs_swap_edge_upper_bound (k : Nat) (_hk : 2 <= k) :
    (k - 1) + (k - 1) - 2 = 2 * k - 4 := by
  have h1 : (k - 1) + (k - 1) = 2 * k - 2 := by
    rw [← Nat.two_mul, Nat.mul_sub_left_distrib, Nat.mul_one]
  rw [h1, Nat.sub_sub]

theorem adj_pairs_empty_when_n_le_k (n k : Nat) (h : n <= k) :
    pairsCount n k = 0 := Nat.sub_eq_zero_of_le h

theorem high_deficiency_conformable_bound (Delta n e : Nat) (h : Delta <= deficiency Delta n (2 * e)) :
    Delta + 2 * e <= Delta * n + 2 * e := by
  unfold deficiency at h
  exact Nat.add_le_add_right (Nat.le_trans h (Nat.sub_le (Delta * n) (2 * e))) (2 * e)

theorem min_degree_half_threshold_odd (n : Nat) :
    (n + 1) / 2 <= (n + 2) / 2 := Nat.div_le_div_right (Nat.le_succ (n + 1))

theorem min_degree_cor_step (n : Nat) (hn : 1 <= n) :
    (n - 1) / 2 + 1 = (n + 1) / 2 := by
  cases n with
  | zero => contradiction
  | succ m =>
    have h1 : (m + 1 - 1) / 2 + 1 = m / 2 + 1 := rfl
    have h2 : m + 1 + 1 = m + 2 := rfl
    rw [h1, h2]
    rw [Nat.add_div_right m (by decide : 0 < 2)]

theorem krr_threshold_sharp_example :
    totalColorBound 4 = 6 /\ 4 * 2 = 8 := by decide

theorem walk3_monotone_in_delta (d1 d2 n : Nat) (h : d1 <= d2) :
    walk3LowerBound d1 n <= walk3LowerBound d2 n := by
  unfold walk3LowerBound
  have hm : 2 * d1 - n <= 2 * d2 - n := Nat.sub_le_sub_right (Nat.mul_le_mul_left 2 h) n
  exact Nat.mul_le_mul h hm

#print axioms pairs_plus_singletons_sum
#print axioms pairs_and_singletons_total_classes
#print axioms deficiency_parity_mod_2
#print axioms parity_lemma_gt_implies_ge_plus_2
#print axioms lemma_padding_order_exact
#print axioms walk3_min_example_7_4
#print axioms cor_total_padding_order
#print axioms pairs_swap_edge_upper_bound
#print axioms min_degree_cor_step
#print axioms walk3_monotone_in_delta

end ConformabilityTotalColoring
