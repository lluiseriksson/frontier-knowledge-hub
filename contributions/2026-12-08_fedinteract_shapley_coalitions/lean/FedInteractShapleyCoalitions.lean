namespace FedInteractShapleyCoalitions

/-- Second-order discrete interaction derivative `v(Sij) - v(Si) - v(Sj) + v(S)`. -/
def discreteDeriv2 (vSij vSi vSj vS : Int) : Int :=
  vSij - vSi - vSj + vS

/-- Grabisch/Fujimoto single-coalition combinatorial numerator `s! * (N - s - 2)!` parameter wrapper. -/
def subsetPairCount (n : Nat) : Nat := n - 2

theorem discreteDeriv2_pair_symm (vSij vSi vSj vS : Int) :
    discreteDeriv2 vSij vSj vSi vS = discreteDeriv2 vSij vSi vSj vS := by
  dsimp [discreteDeriv2]
  rw [Int.sub_eq_add_neg (a := vSij) (b := vSj), Int.sub_eq_add_neg (a := vSij + -vSj) (b := vSi)]
  rw [Int.sub_eq_add_neg (a := vSij) (b := vSi), Int.sub_eq_add_neg (a := vSij + -vSi) (b := vSj)]
  rw [Int.add_assoc vSij (-vSj) (-vSi), Int.add_comm (-vSj) (-vSi)]
  rw [← Int.add_assoc vSij (-vSi) (-vSj)]

theorem discreteDeriv2_additive_vanishes (b ui uj : Int) :
    discreteDeriv2 (b + ui + uj) (b + ui) (b + uj) b = 0 := by
  dsimp [discreteDeriv2]
  rw [Int.sub_eq_add_neg (a := b + ui + uj) (b := b + ui)]
  rw [Int.neg_add (a := b) (b := ui)]
  rw [Int.add_assoc (b + ui) uj (-b + -ui), Int.add_comm uj (-b + -ui)]
  rw [← Int.add_assoc (b + ui) (-b + -ui) uj]
  have hzero : (b + ui) + (-b + -ui) = 0 := by
    rw [Int.add_assoc b ui (-b + -ui), Int.add_comm (-b) (-ui)]
    rw [← Int.add_assoc ui (-ui) (-b), Int.add_right_neg, Int.zero_add, Int.add_right_neg]
  rw [hzero, Int.zero_add]
  rw [Int.sub_eq_add_neg (a := uj) (b := b + uj), Int.neg_add (a := b) (b := uj)]
  rw [← Int.add_assoc uj (-b) (-uj), Int.add_comm uj (-b), Int.add_assoc (-b) uj (-uj)]
  rw [Int.add_right_neg, Int.add_zero, Int.add_comm (-b) b, Int.add_right_neg]

theorem discreteDeriv2_synergy_exact (vS wij : Int) :
    discreteDeriv2 (vS + wij) vS vS vS = wij := by
  dsimp [discreteDeriv2]
  rw [Int.sub_eq_add_neg (a := vS + wij) (b := vS)]
  rw [Int.add_comm vS wij, Int.add_assoc wij vS (-vS), Int.add_right_neg, Int.add_zero]
  rw [Int.sub_eq_add_neg (a := wij) (b := vS), Int.add_assoc wij (-vS) vS]
  rw [Int.add_left_neg, Int.add_zero]

theorem discreteDeriv2_linear_add (a1 b1 c1 d1 a2 b2 c2 d2 : Int) :
    discreteDeriv2 (a1 + a2) (b1 + b2) (c1 + c2) (d1 + d2) =
      discreteDeriv2 a1 b1 c1 d1 + discreteDeriv2 a2 b2 c2 d2 := by
  dsimp [discreteDeriv2]
  rw [Int.sub_eq_add_neg (a := a1 + a2) (b := b1 + b2), Int.neg_add (a := b1) (b := b2)]
  rw [Int.sub_eq_add_neg (a := a1) (b := b1), Int.sub_eq_add_neg (a := a2) (b := b2)]
  have h1 : (a1 + a2) + (-b1 + -b2) = (a1 + -b1) + (a2 + -b2) := by
    rw [Int.add_assoc a1 a2 (-b1 + -b2), Int.add_comm a2 (-b1 + -b2)]
    rw [Int.add_assoc (-b1) (-b2) a2, Int.add_comm (-b2) a2]
    rw [← Int.add_assoc a1 (-b1) (a2 + -b2)]
  rw [h1]
  rw [Int.sub_eq_add_neg (a := (a1 + -b1) + (a2 + -b2)) (b := c1 + c2), Int.neg_add (a := c1) (b := c2)]
  have h2 : ((a1 + -b1) + (a2 + -b2)) + (-c1 + -c2) = ((a1 + -b1) + -c1) + ((a2 + -b2) + -c2) := by
    rw [Int.add_assoc (a1 + -b1) (a2 + -b2) (-c1 + -c2), Int.add_comm (a2 + -b2) (-c1 + -c2)]
    rw [Int.add_assoc (-c1) (-c2) (a2 + -b2), Int.add_comm (-c2) (a2 + -b2)]
    rw [← Int.add_assoc (a1 + -b1) (-c1) ((a2 + -b2) + -c2)]
  rw [h2]
  rw [Int.sub_eq_add_neg (a := (a1 + -b1)) (b := c1), Int.sub_eq_add_neg (a := (a2 + -b2)) (b := c2)]
  rw [Int.add_assoc (a1 + -b1 + -c1) (a2 + -b2 + -c2) (d1 + d2)]
  rw [Int.add_comm (a2 + -b2 + -c2) (d1 + d2), Int.add_assoc d1 d2 (a2 + -b2 + -c2)]
  rw [Int.add_comm d2 (a2 + -b2 + -c2), ← Int.add_assoc (a1 + -b1 + -c1) d1 ((a2 + -b2 + -c2) + d2)]

theorem discreteDeriv2_scale (k a b c d : Int) :
    discreteDeriv2 (k * a) (k * b) (k * c) (k * d) = k * discreteDeriv2 a b c d := by
  dsimp [discreteDeriv2]
  rw [← Int.mul_sub k a b, ← Int.mul_sub k (a - b) c, ← Int.mul_add k (a - b - c) d]

theorem discreteDeriv2_const_zero (c : Int) : discreteDeriv2 c c c c = 0 := by
  dsimp [discreteDeriv2]
  rw [Int.sub_self, Int.sub_eq_add_neg (a := 0) (b := c), Int.zero_add, Int.add_left_neg]

theorem subsetPairCount_nonneg {n : Nat} (_h : 2 <= n) : 0 <= subsetPairCount n := by
  dsimp [subsetPairCount]
  exact Nat.zero_le (n - 2)

theorem subsetPairCount_add_two {n : Nat} (h : 2 <= n) : subsetPairCount n + 2 = n := by
  dsimp [subsetPairCount]
  exact Nat.sub_add_cancel h

theorem sii_denom_pos {n : Nat} (h : 2 <= n) : 0 < n - 1 := by
  have h1 : 1 <= n - 1 := Nat.sub_le_sub_right h 1
  exact h1

theorem sii_uniform_avg_sum {n : Nat} (_h : 2 <= n) :
    (n - 1) * 1 = n - 1 := Nat.mul_one (n - 1)

theorem coalition_weight_total_pos {n1 n2 : Nat} (h1 : 0 < n1) (_h2 : 0 <= n2) :
    0 < n1 + n2 :=
  Nat.lt_of_lt_of_le h1 (Nat.le_add_right n1 n2)

theorem coalition_union_count_assoc (n1 n2 n3 : Nat) :
    n1 + n2 + n3 = n1 + (n2 + n3) := Nat.add_assoc n1 n2 n3

theorem coalition_weighted_delta_zero (th0 n : Int) :
    n * th0 + n * 0 = n * th0 := by
  rw [Int.mul_zero, Int.add_zero]

theorem coalition_convex_lower {w lo x : Int} (hw : 0 <= w) (hl : lo <= x) :
    w * lo <= w * x := Int.mul_le_mul_of_nonneg_left hl hw

theorem coalition_convex_upper {w x hi : Int} (hw : 0 <= w) (hh : x <= hi) :
    w * x <= w * hi := Int.mul_le_mul_of_nonneg_left hh hw

theorem sii_norm_diff_nonneg (a b : Int) : 0 <= (a - b) * (a - b) := by
  cases Int.le_total 0 (a - b) with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -(a - b) := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem drift_cosine_denom_pos {n1 n2 : Nat} (h1 : 0 < n1) (h2 : 0 < n2) :
    0 < n1 * n2 := Nat.mul_pos h1 h2

theorem drift_unit_margin_nonneg {dot normProd : Int} (h : dot <= normProd) :
    0 <= normProd - dot := Int.sub_nonneg.mpr h

theorem coalition_partition_card_le {s n : Nat} (h : s <= n - 2) :
    s <= n := Nat.le_trans h (Nat.sub_le n 2)

theorem pairwise_interaction_count_symm (i j : Nat) : i + j = j + i := Nat.add_comm i j

end FedInteractShapleyCoalitions
