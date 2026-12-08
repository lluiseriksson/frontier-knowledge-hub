namespace FeedbackAnomalySimplexDetector

/-- Adaptive threat score `baseScore + simBonus`. -/
def adaptiveScore (baseScore simBonus : Int) : Int := baseScore + simBonus

/-- Pairwise detector ranking contrast `scorePos - scoreNeg`. -/
def pairwiseContrast (scorePos scoreNeg : Int) : Int := scorePos - scoreNeg

/-- Nonnegative similarity hinge part `if 0 <= s then s else 0`. -/
def posPart (s : Int) : Int := if 0 <= s then s else 0

theorem adaptiveScore_ge_base (baseScore simBonus : Int) (h : 0 <= simBonus) :
    baseScore <= adaptiveScore baseScore simBonus := by
  dsimp [adaptiveScore]
  have h1 := Int.add_le_add_left h baseScore
  rw [Int.add_zero] at h1
  exact h1

theorem adaptiveScore_monotone {b1 b2 s1 s2 : Int} (hb : b1 <= b2) (hs : s1 <= s2) :
    adaptiveScore b1 s1 <= adaptiveScore b2 s2 := by
  dsimp [adaptiveScore]
  exact Int.add_le_add hb hs

theorem adaptiveScore_zero_bonus (baseScore : Int) :
    adaptiveScore baseScore 0 = baseScore := by
  dsimp [adaptiveScore]
  exact Int.add_zero baseScore

theorem posPart_nonneg (s : Int) : 0 <= posPart s := by
  dsimp [posPart]
  split
  · next hp => exact hp
  · exact Int.le_refl 0

theorem posPart_ge_self (s : Int) : s <= posPart s := by
  dsimp [posPart]
  split
  · exact Int.le_refl s
  · next hn => exact Int.le_of_lt (Int.not_le.mp hn)

theorem posPart_nonneg_eq {s : Int} (h : 0 <= s) : posPart s = s := by
  dsimp [posPart]
  split
  · rfl
  · next hn => exact absurd h hn

theorem pairwiseContrast_antisymm (a b : Int) :
    pairwiseContrast a b = -(pairwiseContrast b a) := by
  dsimp [pairwiseContrast]
  rw [Int.neg_sub]

theorem pairwiseContrast_shift (a b c : Int) :
    pairwiseContrast (a + c) (b + c) = pairwiseContrast a b := by
  dsimp [pairwiseContrast]
  rw [Int.sub_eq_add_neg (a := a + c) (b := b + c), Int.neg_add (a := b) (b := c)]
  rw [Int.add_assoc a c (-b + -c), Int.add_comm (-b) (-c), ← Int.add_assoc c (-c) (-b)]
  rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg (a := a) (b := b)]

theorem pairwiseContrast_nonneg_of_rank {a b : Int} (h : b <= a) :
    0 <= pairwiseContrast a b := Int.sub_nonneg.mpr h

theorem simplex_convex_lower {w lo c : Int} (hw : 0 <= w) (hc : lo <= c) :
    w * lo <= w * c := Int.mul_le_mul_of_nonneg_left hc hw

theorem simplex_convex_upper {w hi c : Int} (hw : 0 <= w) (hc : c <= hi) :
    w * c <= w * hi := Int.mul_le_mul_of_nonneg_left hc hw

theorem simplex_weight_norm_nonneg (w1 w2 : Int) : 0 <= w1 * w1 + w2 * w2 := by
  have s1 : 0 <= w1 * w1 := by
    cases Int.le_total 0 w1 with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -w1 := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  have s2 : 0 <= w2 * w2 := by
    cases Int.le_total 0 w2 with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -w2 := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg s1 s2

theorem centroid_shift_sum (x1 x2 d : Int) :
    (x1 + d) + (x2 + d) = (x1 + x2) + 2 * d := by
  rw [Int.add_assoc x1 d (x2 + d), Int.add_comm d (x2 + d), Int.add_assoc x2 d d]
  rw [← Int.two_mul d, ← Int.add_assoc x1 x2 (2 * d)]

theorem topK_query_le_budget (k n : Nat) : Nat.min k n <= k :=
  Nat.min_le_left k n

theorem topK_query_le_pool (k n : Nat) : Nat.min k n <= n :=
  Nat.min_le_right k n

theorem reg_penalty_nonneg {lam normSq : Int} (hl : 0 <= lam) (hn : 0 <= normSq) :
    0 <= lam * normSq := Int.mul_nonneg hl hn

theorem midpoint_convex_excess (a b : Int) : 0 <= (a - b) * (a - b) := by
  cases Int.le_total 0 (a - b) with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -(a - b) := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem detector_ensemble_count_pos {m : Nat} (hm : 1 <= m) : 0 < m := hm

theorem threat_round_advance (t : Nat) : t < t + 1 := Nat.lt_succ_self t

theorem memory_bank_monotone {m1 m2 : Nat} (h : m1 <= m2) : m1 <= m2 + 1 :=
  Nat.le_trans h (Nat.le_succ m2)

end FeedbackAnomalySimplexDetector
