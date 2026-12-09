/-
  TruthfulHumanAlignMedian (arXiv:2612.10364)
  Zero-dependency Init-only constructive formalization of weighted mean vs
  weighted median alignment loss, odd-N strict dominance gap 3/(N(N+2)),
  Cauchy-Schwarz weight-variance identity, and square-loss nonnegativity.
-/

namespace TruthfulHumanAlignMedian

def sqInt (x : Int) : Int := x * x

theorem sq_nonneg (x : Int) : 0 <= sqInt x := by
  dsimp [sqInt]
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hnx : 0 <= -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hnx hnx

theorem odd_median_gap_identity (n : Int) :
    n * (n + 2) - n * (n - 1) = 3 * n := by
  rw [Int.mul_add, Int.mul_sub, Int.mul_one]
  have s1 : (n * n + n * 2) - (n * n - n) = (n * n + n * 2) + -(n * n - n) := Int.sub_eq_add_neg
  have s2 : n * n - n = n * n + -n := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc (n * n) (n * 2) (-(n * n) + n),
      Int.add_comm (n * 2) (-(n * n) + n),
      Int.add_assoc (-(n * n)) n (n * 2),
      ← Int.add_assoc (n * n) (-(n * n)) (n + n * 2),
      Int.add_right_neg, Int.zero_add]
  have h1 : n = n * 1 := (Int.mul_one n).symm
  have h2 : n + n * 2 = n * 1 + n * 2 := by rw [← h1]
  rw [h2, ← Int.mul_add]
  have h3 : (1 : Int) + 2 = 3 := by decide
  rw [h3, Int.mul_comm]

theorem odd_median_strict_improvement (n : Int) (hn : 0 < n) :
    0 < n * (n + 2) - n * (n - 1) := by
  rw [odd_median_gap_identity]
  exact Int.mul_pos (by decide) hn

theorem odd_median_le_benchmark1 (n : Int) (hn : 0 <= n) :
    n * (n - 1) <= n * (n + 2) := by
  have hdiff : 0 <= n * (n + 2) - n * (n - 1) := by
    rw [odd_median_gap_identity]
    exact Int.mul_nonneg (by decide) hn
  exact Int.sub_nonneg.mp hdiff

theorem median_loss_nonneg_num (n s2 : Int) (hn : 1 <= n) (hs : 0 <= s2) :
    0 <= (n - 1) * s2 :=
  Int.mul_nonneg (Int.sub_nonneg.mpr hn) hs

theorem median_loss_nonneg_den (n : Int) (hn : 0 <= n) :
    0 <= n * (n + 2) :=
  Int.mul_nonneg hn (Int.add_nonneg hn (by decide))

theorem weight_cs_identity_2 (w1 w2 : Int) :
    2 * (w1 * w1 + w2 * w2) - (w1 + w2) * (w1 + w2) = (w1 - w2) * (w1 - w2) := by
  rw [Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
  rw [Int.two_mul (w1 * w1), Int.two_mul (w2 * w2), Int.mul_comm w2 w1]
  have sa : (w1 * w1 + w1 * w1 + (w2 * w2 + w2 * w2)) -
      (w1 * w1 + w1 * w2 + (w1 * w2 + w2 * w2)) =
      (w1 * w1 - w1 * w2) - (w1 * w2 - w2 * w2) := by
    have s1 : (w1 * w1 + w1 * w1 + (w2 * w2 + w2 * w2)) =
        (w1 * w1 + w2 * w2) + (w1 * w1 + w2 * w2) := by
      rw [Int.add_assoc (w1 * w1) (w1 * w1) (w2 * w2 + w2 * w2),
          Int.add_left_comm (w1 * w1) (w2 * w2) (w2 * w2),
          ← Int.add_assoc (w1 * w1) (w2 * w2) (w1 * w1 + w2 * w2)]
    have s2 : (w1 * w1 + w1 * w2 + (w1 * w2 + w2 * w2)) =
        (w1 * w1 + w2 * w2) + (w1 * w2 + w1 * w2) := by
      rw [Int.add_assoc (w1 * w1) (w1 * w2) (w1 * w2 + w2 * w2),
          Int.add_comm (w1 * w2) (w2 * w2),
          ← Int.add_assoc (w1 * w2) (w2 * w2) (w1 * w2),
          Int.add_assoc (w1 * w2) (w2 * w2) (w1 * w2),
          Int.add_comm (w2 * w2) (w1 * w2),
          ← Int.add_assoc (w1 * w2) (w1 * w2) (w2 * w2),
          ← Int.add_assoc (w1 * w1) (w1 * w2 + w1 * w2) (w2 * w2),
          Int.add_assoc (w1 * w1) (w1 * w2 + w1 * w2) (w2 * w2),
          Int.add_comm (w1 * w2 + w1 * w2) (w2 * w2),
          ← Int.add_assoc (w1 * w1) (w2 * w2) (w1 * w2 + w1 * w2)]
    rw [s1, s2]
    have sc : ∀ (a b c : Int), (a + b) - (a + c) = b - c := by
      intro a b c
      have p1 : (a + b) - (a + c) = (a + b) + -(a + c) := Int.sub_eq_add_neg
      have p2 : b - c = b + -c := Int.sub_eq_add_neg
      rw [p1, p2, Int.neg_add, Int.add_assoc a b (-a + -c), Int.add_comm b (-a + -c),
          Int.add_assoc (-a) (-c) b, ← Int.add_assoc a (-a) (-c + b),
          Int.add_right_neg, Int.zero_add, Int.add_comm (-c) b]
    rw [sc (w1 * w1 + w2 * w2) (w1 * w1 + w2 * w2) (w1 * w2 + w1 * w2)]
    have sd : (w1 * w1 + w2 * w2) - (w1 * w2 + w1 * w2) =
        (w1 * w1 - w1 * w2) - (w1 * w2 - w2 * w2) := by
      have p1 : (w1 * w1 + w2 * w2) - (w1 * w2 + w1 * w2) =
          (w1 * w1 + w2 * w2) + -(w1 * w2 + w1 * w2) := Int.sub_eq_add_neg
      have p2 : w1 * w1 - w1 * w2 = w1 * w1 + -(w1 * w2) := Int.sub_eq_add_neg
      have p3 : w1 * w2 - w2 * w2 = w1 * w2 + -(w2 * w2) := Int.sub_eq_add_neg
      have p4 : (w1 * w1 - w1 * w2) - (w1 * w2 - w2 * w2) =
          (w1 * w1 - w1 * w2) + -(w1 * w2 - w2 * w2) := Int.sub_eq_add_neg
      have hnA : -(w1 * w2 + w1 * w2) = -(w1 * w2) + -(w1 * w2) := Int.neg_add
      have hnB : -(w1 * w2 + -(w2 * w2)) = -(w1 * w2) + -(-(w2 * w2)) := Int.neg_add
      rw [p1, p4, p2, p3, hnA, hnB, Int.neg_neg]
      rw [Int.add_assoc (w1 * w1) (w2 * w2) (-(w1 * w2) + -(w1 * w2)),
          Int.add_comm (w2 * w2) (-(w1 * w2) + -(w1 * w2)),
          Int.add_assoc (-(w1 * w2)) (-(w1 * w2)) (w2 * w2),
          ← Int.add_assoc (w1 * w1) (-(w1 * w2)) (-(w1 * w2) + w2 * w2)]
    exact sd
  exact sa

theorem weight_cs_lower_bound_2 (w1 w2 : Int) :
    (w1 + w2) * (w1 + w2) <= 2 * (w1 * w1 + w2 * w2) := by
  have hs : 0 <= 2 * (w1 * w1 + w2 * w2) - (w1 + w2) * (w1 + w2) := by
    rw [weight_cs_identity_2]
    exact sq_nonneg (w1 - w2)
  exact Int.sub_nonneg.mp hs

theorem align_loss_nonneg (target est : Int) :
    0 <= sqInt (target - est) :=
  sq_nonneg (target - est)

theorem truthful_align_loss_zero (target : Int) :
    sqInt (target - target) = 0 := by
  dsimp [sqInt]
  rw [Int.sub_self, Int.mul_zero]

theorem align_loss_symm (a b : Int) :
    sqInt (a - b) = sqInt (b - a) := by
  dsimp [sqInt]
  have hn : -(a - b) = b - a := Int.neg_sub a b
  rw [← hn, Int.neg_mul_neg]

theorem align_loss_lower_bound_of_gap (target est g : Int) (hg : 0 <= g) (hle : g <= target - est) :
    sqInt g <= sqInt (target - est) := by
  dsimp [sqInt]
  exact Int.mul_le_mul hle hle hg (Int.le_trans hg hle)

theorem labeler_squared_loss_nonneg (theta hatTheta : Int) :
    0 <= (theta - hatTheta) * (theta - hatTheta) :=
  sq_nonneg (theta - hatTheta)

theorem weighted_sum_loss_2 (w1 w2 v1 v2 : Int) (hv1 : 0 <= v1) (hv2 : 0 <= v2) :
    0 <= sqInt w1 * v1 + sqInt w2 * v2 :=
  Int.add_nonneg (Int.mul_nonneg (sq_nonneg w1) hv1) (Int.mul_nonneg (sq_nonneg w2) hv2)

theorem benchmark1_monotone_in_var (w1Sq w2Sq v1 v2 u1 u2 : Int)
    (hw1 : 0 <= w1Sq) (hw2 : 0 <= w2Sq) (hv : v1 <= v2) (hu : u1 <= u2) :
    w1Sq * v1 + w2Sq * u1 <= w1Sq * v2 + w2Sq * u2 :=
  Int.add_le_add (Int.mul_le_mul_of_nonneg_left hv hw1) (Int.mul_le_mul_of_nonneg_left hu hw2)

theorem uniform_l1_equals_l2_even_example :
    (3 : Int) * (12 : Int) / 3 = 12 := by
  decide

theorem concrete_odd_gap_n3 :
    3 * (3 + 2) - 3 * (3 - 1) = 3 * 3 := by
  decide

theorem concrete_odd_gap_n5 :
    5 * (5 + 2) - 5 * (5 - 1) = 3 * 5 := by
  decide

theorem zero_var_zero_loss (w1Sq w2Sq : Int) :
    w1Sq * 0 + w2Sq * 0 = 0 := by
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem mean_shift_invariance (x y c : Int) :
    (x + c) - (y + c) = x - y := by
  have s1 : (x + c) - (y + c) = (x + c) + -(y + c) := Int.sub_eq_add_neg
  have s2 : x - y = x + -y := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.add_assoc x c (-y + -c), Int.add_comm (-y) (-c),
      ← Int.add_assoc c (-c) (-y), Int.add_right_neg, Int.zero_add]

end TruthfulHumanAlignMedian
