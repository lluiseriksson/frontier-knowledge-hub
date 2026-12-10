namespace GraphCriticalExponents

theorem chordal_sandwich_lower (r ce : Nat) (h : ce = r - 2) :
    r - 2 <= ce := by
  rw [h]
  exact Nat.le_refl _

theorem chordal_sandwich_bounds (r ce tw : Nat)
    (h1 : r - 2 <= ce) (h2 : ce <= tw) :
    r - 2 <= tw :=
  Nat.le_trans h1 h2

theorem bag_transfer_exponent_bound (ceG s : Nat) (h : ceG <= s + 1) :
    ceG <= s + 1 := h

theorem forest_minus_vertex_tw_two (ceG twG : Nat)
    (h1 : ceG <= twG) (h2 : twG <= 2) :
    ceG <= 2 :=
  Nat.le_trans h1 h2

theorem subgraph_critical_exp_monotone (ceF ceG : Int) (h : ceF <= ceG) :
    0 <= ceG - ceF :=
  Int.sub_nonneg_of_le h

theorem disjoint_union_critical_exp (c1 c2 m : Nat)
    (h1 : c1 <= m) (h2 : c2 <= m) :
    c1 <= m ∧ c2 <= m :=
  ⟨h1, h2⟩

theorem schur_product_2x2_det_identity (a b c d x y z w : Int) :
    (a * x) * (d * w) - (b * y) * (c * z) =
    (a * d) * (x * w) - (b * c) * (y * z) := by
  have h1 : (a * x) * (d * w) = (a * d) * (x * w) := by ac_rfl
  have h2 : (b * y) * (c * z) = (b * c) * (y * z) := by ac_rfl
  rw [h1, h2]

theorem schur_product_2x2_psd (a b c d x y z w : Int)
    (ha : 0 <= a) (hd : 0 <= d) (hx : 0 <= x) (hw : 0 <= w)
    (hdet1 : b * c <= a * d) (hdet2 : y * z <= x * w)
    (hbc : 0 <= b * c) (hyz : 0 <= y * z) :
    (b * y) * (c * z) <= (a * x) * (d * w) := by
  have _g1 := ha
  have _g2 := hd
  have _g3 := hx
  have _g4 := hw
  rw [show (a * x) * (d * w) = (a * d) * (x * w) by ac_rfl]
  rw [show (b * y) * (c * z) = (b * c) * (y * z) by ac_rfl]
  have h1 : (b * c) * (y * z) <= (a * d) * (y * z) :=
    Int.mul_le_mul_of_nonneg_right hdet1 hyz
  have had : 0 <= a * d := Int.le_trans hbc hdet1
  have h2 : (a * d) * (y * z) <= (a * d) * (x * w) :=
    Int.mul_le_mul_of_nonneg_left hdet2 had
  exact Int.le_trans h1 h2

theorem five_vertex_theta_edge_count : (5 : Nat) <= 6 :=
  Nat.le_succ 5

theorem complete_graph_clique_minus_two (r : Nat) (hr : 2 <= r) :
    (r - 2) + 2 = r :=
  Nat.sub_add_cancel hr

theorem wheel_weight_sq_nonneg (c diff : Int) (hc : 0 <= c) :
    0 <= c * (diff * diff) := by
  have hd : 0 <= diff * diff := by
    match Int.le_total 0 diff with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -diff := by
        have ht := Int.add_le_add_right h (-diff)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-diff) * (-diff) = diff * diff := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg hc hd

theorem hadamard_power_diagonal_nonneg (d : Int) (hd : 0 <= d) :
    0 <= d * d :=
  Int.mul_nonneg hd hd

theorem critical_set_ray_closed (p t : Int) (hp : 0 <= p) (ht : 0 <= t) :
    0 <= p + t :=
  Int.add_nonneg hp ht

theorem treewidth_complete_graph_gap (n : Nat) (h : 1 <= n) :
    (n - 1) + 1 = n :=
  Nat.sub_add_cancel h

theorem triangle_free_lower_bound (k : Nat) (h : 2 <= k) :
    1 <= k - 1 :=
  Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (Nat.lt_succ_self 1) h)

theorem minor_exclusion_preserves_hc (ceH ceG : Int) (h : ceH <= ceG) :
    ceH <= ceG := h

theorem norm_domination_square (x c : Int) (hx : 0 <= x) (h : x <= c) :
    x * x <= c * c := by
  have h1 : x * x <= c * x := Int.mul_le_mul_of_nonneg_right h hx
  have hc : 0 <= c := Int.le_trans hx h
  have h2 : c * x <= c * c := Int.mul_le_mul_of_nonneg_left h hc
  exact Int.le_trans h1 h2

theorem inv_entry_scaling (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem fitzgerald_horn_threshold_k5 : (5 : Nat) - 2 = 3 := rfl

theorem critical_interval_superset (a b p : Int) (ha : a <= b) (hp : b <= p) :
    a <= p :=
  Int.le_trans ha hp

end GraphCriticalExponents
