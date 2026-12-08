namespace ActivationSpaceOodDetection

/-- Strictly positive normalization denominator `wNormSq + eps`. -/
def normDenomPos (wNormSq eps : Int) : Int := wNormSq + eps

/-- In-distribution vs OOD detection margin `scoreId - scoreOod`. -/
def oodMargin (scoreId scoreOod : Int) : Int := scoreId - scoreOod

/-- Partitioned aggregate sum over `p` blocks. -/
def partSum2 (g1 g2 : Int) : Int := g1 + g2

theorem normDenomPos_strict {wNormSq eps : Int} (hw : 0 <= wNormSq) (he : 0 < eps) :
    0 < normDenomPos wNormSq eps := by
  dsimp [normDenomPos]
  have h1 := Int.add_lt_add_of_le_of_lt hw he
  rw [Int.zero_add] at h1
  exact h1

theorem normDenomPos_ge_eps {wNormSq eps : Int} (hw : 0 <= wNormSq) :
    eps <= normDenomPos wNormSq eps := by
  dsimp [normDenomPos]
  have h1 := Int.add_le_add_right hw eps
  rw [Int.zero_add] at h1
  exact h1

theorem oodMargin_nonneg_of_sep {scoreId scoreOod : Int} (h : scoreOod <= scoreId) :
    0 <= oodMargin scoreId scoreOod := by
  dsimp [oodMargin]
  exact Int.sub_nonneg.mpr h

theorem oodMargin_antisymm (a b : Int) : oodMargin a b = -(oodMargin b a) := by
  dsimp [oodMargin]
  rw [Int.neg_sub]

theorem oodMargin_shift (a b c : Int) :
    oodMargin (a + c) (b + c) = oodMargin a b := by
  dsimp [oodMargin]
  rw [Int.sub_eq_add_neg (a := a + c) (b := b + c), Int.neg_add (a := b) (b := c)]
  rw [Int.add_assoc a c (-b + -c), Int.add_comm (-b) (-c)]
  rw [← Int.add_assoc c (-c) (-b), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := a) (b := b)]

theorem oodMargin_scale {k a b : Int} (hk : 0 <= k) (h : b <= a) :
    0 <= oodMargin (k * a) (k * b) := by
  dsimp [oodMargin]
  rw [← Int.mul_sub k a b]
  exact Int.mul_nonneg hk (Int.sub_nonneg.mpr h)

theorem partSum2_comm (g1 g2 : Int) : partSum2 g1 g2 = partSum2 g2 g1 :=
  Int.add_comm g1 g2

theorem partSum2_lower_envelope {lo g1 g2 : Int} (h1 : lo <= g1) (h2 : lo <= g2) :
    2 * lo <= partSum2 g1 g2 := by
  dsimp [partSum2]
  rw [Int.two_mul]
  exact Int.add_le_add h1 h2

theorem partSum2_upper_envelope {hi g1 g2 : Int} (h1 : g1 <= hi) (h2 : g2 <= hi) :
    partSum2 g1 g2 <= 2 * hi := by
  dsimp [partSum2]
  rw [Int.two_mul]
  exact Int.add_le_add h1 h2

theorem activation_sq_nonneg (f : Int) : 0 <= f * f := by
  cases Int.le_total 0 f with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -f := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem weight_norm_sq_nonneg (w1 w2 : Int) : 0 <= w1 * w1 + w2 * w2 :=
  Int.add_nonneg (activation_sq_nonneg w1) (activation_sq_nonneg w2)

theorem binary_calibration_complement (r : Int) (h : r <= 1) : 0 <= 1 - r :=
  Int.sub_nonneg.mpr h

theorem partition_count_pos {p : Nat} (hp : 1 <= p) : 0 < p := hp

theorem channel_layer_product_pos {layers ch : Nat} (hl : 1 <= layers) (hc : 1 <= ch) :
    1 <= layers * ch := Nat.mul_le_mul hl hc

theorem feature_dim_advance (d : Nat) : d < d + 1 := Nat.lt_succ_self d

theorem fpr95_threshold_monotone {t1 t2 : Int} (h : t1 <= t2) : 0 <= t2 - t1 :=
  Int.sub_nonneg.mpr h

theorem auroc_perfect_sep_nonneg (pairOk : Nat) : 0 <= pairOk := Nat.zero_le pairOk

theorem activation_relu_zero_floor (x : Int) (_h : 0 <= x) : x - 0 = x := Int.sub_zero x

theorem batch_score_sum_assoc (s1 s2 s3 : Int) : s1 + s2 + s3 = s1 + (s2 + s3) :=
  Int.add_assoc s1 s2 s3

theorem logit_symmetry_cancel (z : Int) : z + (-z) = 0 := Int.add_right_neg z

end ActivationSpaceOodDetection
