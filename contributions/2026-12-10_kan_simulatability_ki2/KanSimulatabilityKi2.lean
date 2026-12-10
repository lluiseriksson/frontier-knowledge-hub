namespace KanSimulatabilityKi2

theorem ki_n_le_ki_e (kie k n : Int)
    (hkie : 0 <= kie) (hk : 0 < k) (hn : 0 <= n) :
    kie * k <= kie * (k + n) := by
  have _hk := hk
  exact Int.mul_le_mul_of_nonneg_left (Int.le_add_of_nonneg_right hn) hkie

theorem ki_e_le_f (f s : Int) (hf : 0 <= f) (hs : 0 <= s) (hs1 : s <= 1) :
    f * s <= f := by
  have _hs := hs
  have hm := Int.mul_le_mul_of_nonneg_left hs1 hf
  rw [Int.mul_one] at hm
  exact hm

theorem ki_e_le_s (f s : Int) (hf : 0 <= f) (hf1 : f <= 1) (hs : 0 <= s) :
    f * s <= s := by
  have _hf := hf
  have hm := Int.mul_le_mul_of_nonneg_right hf1 hs
  rw [Int.one_mul] at hm
  exact hm

theorem ki_n_size_factor_bound (f s k n : Int)
    (hf : 0 <= f) (hf1 : f <= 1) (hs : 0 <= s) (hs1 : s <= 1) (hk : 0 <= k) (hn : 0 <= n) :
    (f * s) * k <= 1 * k := by
  have _hn := hn
  have hfs : f * s <= 1 := Int.le_trans (ki_e_le_s f s hf hf1 hs) hs1
  exact Int.mul_le_mul_of_nonneg_right hfs hk

theorem comparison_cross_multiply (fa sa ka fb sb kb : Int)
    (hfb : 0 < fb) (hsb : 0 < sb) (hka : 0 < ka) (hkb : 0 < kb)
    (h : fa * sa * kb > fb * sb * ka) :
    0 < fa * sa * kb - fb * sb * ka := by
  have _hfb := hfb
  have _hsb := hsb
  have _hka := hka
  have _hkb := hkb
  exact Int.sub_pos_of_lt h

theorem fidelity_slack_nonneg (rms std : Int) (h : rms <= std) :
    0 <= std - rms :=
  Int.sub_nonneg_of_le h

theorem sparsity_penalty_complement (mu n : Int) (h : mu <= n) :
    0 <= n - mu :=
  Int.sub_nonneg_of_le h

theorem edge_count_positive (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem layer_error_monotone (lam e d : Int)
    (hl : 0 <= lam) (he : 0 <= e) (hd : 0 <= d) :
    0 <= lam * e + d :=
  Int.add_nonneg (Int.mul_nonneg hl he) hd

theorem zero_edge_penalty_unit (f : Int) :
    f * 1 = f :=
  Int.mul_one f

theorem spline_depth_step (l : Nat) : l < l + 1 := Nat.lt_succ_self l

theorem library_match_zero_error (g n_net : Int) (h : g = n_net) :
    g - n_net = 0 := by
  rw [h, Int.sub_self]

theorem parsimony_penalty_nonneg (k n : Int) (hk : 0 <= k) (hn : 0 <= n) :
    0 <= k + n :=
  Int.add_nonneg hk hn

theorem additive_kan_basis_count (d : Nat) :
    2 * d + 1 - 1 = 2 * d :=
  Nat.add_sub_cancel (2 * d) 1

theorem simulatability_trans (a b c : Int) (h1 : a <= b) (h2 : b <= c) :
    a <= c :=
  Int.le_trans h1 h2

theorem symbolic_fit_gap_symm (a b : Int) :
    (a - b) + (b - a) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : a + -b + (b + -a) = (a + -a) + (-b + b) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem pruning_reduces_edges (n1 n2 : Nat) (h : n1 <= n2) :
    0 <= n2 - n1 := by
  have _h := h
  exact Nat.zero_le (n2 - n1)

theorem complexity_weight_nonneg (w : Int) (hw : 0 <= w) :
    0 <= w + 0 := by
  rw [Int.add_zero]
  exact hw

theorem layer_product_assoc (l1 l2 e : Int) :
    (l1 * l2) * e = l1 * (l2 * e) :=
  Int.mul_assoc l1 l2 e

theorem nonneg_rms_certification (r s : Int) (hr : 0 <= r) (hs : 0 < s) :
    0 <= r * s :=
  Int.mul_nonneg hr (Int.le_of_lt hs)

end KanSimulatabilityKi2
