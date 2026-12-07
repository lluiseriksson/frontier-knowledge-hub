namespace WeightedKSetPackingTight

def effRank (n maxSetSz : Nat) : Nat := Nat.min n maxSetSz

def approxNum4 (k numEps denEps l : Nat) : Nat := k + 4 * numEps * k / denEps + 4 * l

def hardDetNum (k : Nat) : Nat := k

def paddingExtraCoords (k p : Nat) : Nat := k - 4 * p

def isValidPadding (k p : Nat) : Bool := Nat.ble (4 * p) k

def maxCandSubset (n : Nat) : Nat := 1 + n

theorem eff_rank_le_n (n maxSz : Nat) : effRank n maxSz <= n :=
  Nat.min_le_left n maxSz

theorem eff_rank_le_max_sz (n maxSz : Nat) : effRank n maxSz <= maxSz :=
  Nat.min_le_right n maxSz

theorem eff_rank_le_k (n maxSz k : Nat) (hMax : maxSz <= k) :
    effRank n maxSz <= k :=
  Nat.le_trans (eff_rank_le_max_sz n maxSz) hMax

theorem eff_rank_pos (n maxSz : Nat) (hn : 1 <= n) (hm : 1 <= maxSz) :
    1 <= effRank n maxSz := by
  unfold effRank
  exact Nat.le_min.mpr ⟨hn, hm⟩

theorem greedy_charging_bound (optW gW kEff k : Nat) (h : optW <= kEff * gW) (hk : kEff <= k) :
    optW <= k * gW :=
  Nat.le_trans h (Nat.mul_le_mul_right gW hk)

theorem greedy_small_rank_branch (kEff l : Nat) (h : kEff < l) :
    4 * kEff < 4 * l :=
  Nat.mul_lt_mul_of_pos_left h (Nat.succ_pos 3)

theorem singleton_vs_kset_ratio (k s w1 : Nat) (hk : 1 <= k) (hw : w1 < 2 * s) :
    k * w1 < 2 * (k * s) := by
  have h1 : k * w1 < k * (2 * s) := Nat.mul_lt_mul_of_pos_left hw hk
  have hswap : k * (2 * s) = 2 * (k * s) := by
    rw [← Nat.mul_assoc k 2 s, Nat.mul_comm k 2, Nat.mul_assoc 2 k s]
  rw [← hswap]
  exact h1

theorem approx_ge_quarter_k (k numEps denEps l : Nat) :
    k <= approxNum4 k numEps denEps l := by
  unfold approxNum4
  exact Nat.le_trans (Nat.le_add_right k (4 * numEps * k / denEps))
    (Nat.le_add_right (k + 4 * numEps * k / denEps) (4 * l))

theorem approx_four_l_le (k numEps denEps l : Nat) :
    4 * l <= approxNum4 k numEps denEps l := by
  unfold approxNum4
  exact Nat.le_add_left (4 * l) (k + 4 * numEps * k / denEps)

theorem hardness_ratio_factor_two (k : Nat) :
    k <= 2 * k := by
  rw [Nat.two_mul]
  exact Nat.le_add_right k k

theorem padding_total_coords (k p : Nat) (hp : 4 * p <= k) :
    4 * p + paddingExtraCoords k p = k := by
  unfold paddingExtraCoords
  rw [Nat.add_comm, Nat.sub_add_cancel hp]

theorem padding_preserves_bound_8 (k p : Nat) (hp : 4 * p <= k) :
    8 * p <= 2 * k := by
  have h8 : 8 * p = 2 * (4 * p) := by
    rw [← Nat.mul_assoc 2 4 p]
  rw [h8]
  exact Nat.mul_le_mul_left 2 hp

theorem valid_padding_52_13 : isValidPadding 52 13 = true := rfl

theorem valid_padding_20_5 : isValidPadding 20 5 = true := rfl

theorem padding_zero_gap_at_4p (p : Nat) :
    paddingExtraCoords (4 * p) p = 0 := by
  unfold paddingExtraCoords
  exact Nat.sub_self (4 * p)

theorem downward_closure_sum_le (a1 a2 b1 b2 s : Nat)
    (h1 : a1 <= b1) (h2 : a2 <= b2) (hs : b1 + b2 <= s) :
    a1 + a2 <= s :=
  Nat.le_trans (Nat.add_le_add h1 h2) hs

theorem marginal_positive_support_add (a b : Nat) (ha : 1 <= a) (hb : 1 <= b) :
    2 <= a + b :=
  Nat.add_le_add ha hb

theorem singleton_packing_optimal_eq (w : Nat) :
    1 * w = w :=
  Nat.one_mul w

theorem closed_neighborhood_self_mem (k : Nat) (hk : 1 <= k) :
    0 < k := hk

theorem max_cand_positive (n : Nat) : 1 <= maxCandSubset n :=
  Nat.le_add_right 1 n

end WeightedKSetPackingTight
