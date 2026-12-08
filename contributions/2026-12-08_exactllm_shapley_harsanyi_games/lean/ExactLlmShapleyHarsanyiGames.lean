namespace ExactLlmShapleyHarsanyiGames

/-- Second-order Harsanyi dividend on pair `{i, j}` from coalition utilities. -/
def pairDividend (vij vi vj v0 : Int) : Int := vij - vi - vj + v0

/-- Scaled relative squared error numerator `||phiHat - phi||^2` in 2D. -/
def rseNum2 (h1 p1 h2 p2 : Int) : Int :=
  (h1 - p1) * (h1 - p1) + (h2 - p2) * (h2 - p2)

/-- Log-odds contrast score `targetLogSum - compLogSum`. -/
def logOddsMargin (targetVal compVal : Int) : Int := targetVal - compVal

theorem pairDividend_reconstruction (vij vi vj v0 : Int) :
    v0 + (vi - v0) + (vj - v0) + pairDividend vij vi vj v0 = vij := by
  dsimp [pairDividend]
  rw [Int.add_comm v0 (vi - v0), Int.sub_add_cancel]
  rw [Int.sub_eq_add_neg (a := vj) (b := v0)]
  rw [Int.sub_eq_add_neg (a := vij) (b := vi), Int.sub_eq_add_neg (a := vij + -vi) (b := vj)]
  rw [Int.add_assoc vi (vj + -v0) (vij + -vi + -vj + v0)]
  rw [← Int.add_assoc (vj + -v0) (vij + -vi + -vj) v0]
  rw [Int.add_assoc vj (-v0) (vij + -vi + -vj), Int.add_comm (-v0) (vij + -vi + -vj)]
  rw [← Int.add_assoc vj (vij + -vi + -vj) (-v0)]
  rw [Int.add_assoc (vj + (vij + -vi + -vj)) (-v0) v0, Int.add_left_neg, Int.add_zero]
  rw [Int.add_comm vj (vij + -vi + -vj), Int.add_assoc (vij + -vi) (-vj) vj, Int.add_left_neg, Int.add_zero]
  rw [Int.add_comm vi (vij + -vi), Int.add_assoc vij (-vi) vi, Int.add_left_neg, Int.add_zero]

theorem pairDividend_empty_vanish (v0 : Int) :
    pairDividend v0 v0 v0 v0 = 0 := by
  dsimp [pairDividend]
  rw [Int.sub_self, Int.sub_eq_add_neg (a := 0) (b := v0), Int.zero_add, Int.add_left_neg]

theorem pairDividend_additive_zero (v0 u1 u2 : Int) :
    pairDividend (v0 + u1 + u2) (v0 + u1) (v0 + u2) v0 = 0 := by
  dsimp [pairDividend]
  rw [Int.sub_eq_add_neg (a := v0 + u1 + u2) (b := v0 + u1), Int.neg_add (a := v0) (b := u1)]
  rw [Int.add_assoc (v0 + u1) u2 (-v0 + -u1), Int.add_comm u2 (-v0 + -u1)]
  rw [← Int.add_assoc (v0 + u1) (-v0 + -u1) u2]
  have hz : (v0 + u1) + (-v0 + -u1) = 0 := by
    rw [Int.add_assoc v0 u1 (-v0 + -u1), Int.add_comm (-v0) (-u1)]
    rw [← Int.add_assoc u1 (-u1) (-v0), Int.add_right_neg, Int.zero_add, Int.add_right_neg]
  rw [hz, Int.zero_add]
  rw [Int.sub_eq_add_neg (a := u2) (b := v0 + u2), Int.neg_add (a := v0) (b := u2)]
  rw [← Int.add_assoc u2 (-v0) (-u2), Int.add_comm u2 (-v0), Int.add_assoc (-v0) u2 (-u2)]
  rw [Int.add_right_neg, Int.add_zero, Int.add_comm (-v0) v0, Int.add_right_neg]

theorem rseNum2_nonneg (h1 p1 h2 p2 : Int) : 0 <= rseNum2 h1 p1 h2 p2 := by
  dsimp [rseNum2]
  have s1 : 0 <= (h1 - p1) * (h1 - p1) := by
    cases Int.le_total 0 (h1 - p1) with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -(h1 - p1) := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  have s2 : 0 <= (h2 - p2) * (h2 - p2) := by
    cases Int.le_total 0 (h2 - p2) with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -(h2 - p2) := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg s1 s2

theorem rseNum2_exact_match_zero (p1 p2 : Int) : rseNum2 p1 p1 p2 p2 = 0 := by
  dsimp [rseNum2]
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem rseNum2_symm (h1 p1 h2 p2 : Int) :
    rseNum2 p1 h1 p2 h2 = rseNum2 h1 p1 h2 p2 := by
  dsimp [rseNum2]
  have hn1 : p1 - h1 = -(h1 - p1) := by rw [Int.neg_sub]
  have hn2 : p2 - h2 = -(h2 - p2) := by rw [Int.neg_sub]
  rw [hn1, hn2, Int.neg_mul_neg (h1 - p1) (h1 - p1), Int.neg_mul_neg (h2 - p2) (h2 - p2)]

theorem logOddsMargin_shift (a b c : Int) :
    logOddsMargin (a + c) (b + c) = logOddsMargin a b := by
  dsimp [logOddsMargin]
  rw [Int.sub_eq_add_neg (a := a + c) (b := b + c), Int.neg_add (a := b) (b := c)]
  rw [Int.add_assoc a c (-b + -c), Int.add_comm (-b) (-c), ← Int.add_assoc c (-c) (-b)]
  rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg (a := a) (b := b)]

theorem logOddsMargin_antisymm (a b : Int) :
    logOddsMargin a b = -(logOddsMargin b a) := by
  dsimp [logOddsMargin]
  rw [Int.neg_sub]

theorem singleton_dividend_matches_marginal (v0 vi : Int) :
    v0 + (vi - v0) = vi := by
  rw [Int.add_comm v0 (vi - v0), Int.sub_add_cancel]

theorem coalition_size_card_pos {t : Nat} (h : 1 <= t) : 0 < t := h

theorem interaction_denom_pos {t : Nat} (h : 2 <= t) : 0 < t - 1 :=
  Nat.sub_le_sub_right h 1

theorem two_player_efficiency_scaled (m1 m2 m12 : Int) :
    (2 * m1 + m12) + (2 * m2 + m12) = 2 * (m1 + m2 + m12) := by
  rw [Int.add_assoc (2 * m1) m12 (2 * m2 + m12), Int.add_comm m12 (2 * m2 + m12)]
  rw [Int.add_assoc (2 * m2) m12 m12, ← Int.two_mul m12]
  rw [← Int.add_assoc (2 * m1) (2 * m2) (2 * m12)]
  rw [← Int.mul_add 2 m1 m2, ← Int.mul_add 2 (m1 + m2) m12]

theorem empty_coalition_base_zero : (0 : Int) + 0 = 0 := rfl

theorem shapley_perm_count_pos {n : Nat} (h : 1 <= n) : 0 < n := h

theorem subset_count_double (n : Nat) : 2 ^ (n + 1) = 2 ^ n + 2 ^ n := by
  rw [Nat.pow_succ, Nat.mul_two]

theorem harsanyi_singleton_share_twice (m : Int) : 2 * m = m + m := Int.two_mul m

theorem player_symm_shapley_eq {p1 p2 : Int} (h : p1 = p2) : p1 - p2 = 0 := by
  rw [h, Int.sub_self]

theorem null_player_zero_contrib (vS : Int) : vS - vS = 0 := Int.sub_self vS

theorem exactllm_budget_power_monotone {n1 n2 : Nat} (h : n1 <= n2) :
    2 ^ n1 <= 2 ^ n2 := Nat.pow_le_pow_right (by decide : 0 < 2) h

theorem exactllm_norm_denom_pos {phiNormSq : Int} (h : 0 < phiNormSq) :
    0 < phiNormSq := h

end ExactLlmShapleyHarsanyiGames
