/-
  arXiv:2612.10777 — SMC Effective Sample Size Cauchy-Schwarz & Tempering Schedule Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SmcEssTemperingBounds

def sq (x : Int) : Int := x * x
def sum2 (w1 w2 : Int) : Int := w1 + w2
def sqSum2 (w1 w2 : Int) : Int := sq w1 + sq w2
def sum3 (w1 w2 w3 : Int) : Int := w1 + w2 + w3
def sqSum3 (w1 w2 w3 : Int) : Int := sq w1 + sq w2 + sq w3

theorem sq_nonneg (x : Int) : 0 <= sq x := by
  unfold sq
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hmul : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hmul
    exact hmul

private theorem sub_to_add {a b c : Int} (h : a - b = c) : a = b + c := by
  have h2 : b + (a - b) = a := by
    rw [Int.sub_eq_add_neg, Int.add_comm a (-b), ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  rw [← h2, h]

private theorem add_sub_left_eq (x y z : Int) : (x + y) - (x + z) = y - z := by
  rw [Int.add_comm x y, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc y x (-x + -z), ← Int.add_assoc x (-x) (-z), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg]

private theorem sub_chain (a b c : Int) : (b - a) + (c - b) = c - a := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_comm b (-a), Int.add_assoc (-a) b (c + -b), Int.add_comm b (c + -b)]
  rw [Int.add_assoc c (-b) b, Int.add_left_neg, Int.add_zero, Int.add_comm (-a) c]

theorem pair_sq_expand (x y : Int) :
    sq (x - y) = (sq x + sq y) - 2 * (x * y) := by
  unfold sq
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
  rw [Int.two_mul (x * y), Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc (x * x) (-(x * y)) (-(x * y) + y * y)]
  rw [← Int.add_assoc (-(x * y)) (-(x * y)) (y * y)]
  rw [Int.add_comm (-(x * y) + -(x * y)) (y * y)]
  rw [← Int.add_assoc (x * x) (y * y) (-(x * y) + -(x * y))]
  have hneg : -(x * y) + -(x * y) = -(x * y + x * y) := (Int.neg_add).symm
  rw [hneg]

theorem sub_add_sub (p q u v : Int) :
    (p - u) + (q - v) = (p + q) - (u + v) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc p (-u) (q + -v), Int.add_comm (-u) (q + -v)]
  rw [Int.add_assoc q (-v) (-u), ← Int.add_assoc p q (-v + -u)]
  rw [Int.add_comm (-v) (-u)]

theorem cyclic_pair_sum (a b c : Int) :
    (a + b) + (b + c) + (c + a) = 2 * (a + b + c) := by
  rw [Int.two_mul]
  rw [Int.add_assoc (a + b) (b + c) (c + a)]
  rw [Int.add_comm (b + c) (c + a)]
  rw [Int.add_assoc c a (b + c)]
  rw [← Int.add_assoc (a + b) c (a + (b + c))]
  rw [← Int.add_assoc a b c]

theorem ess2_lower_identity (w1 w2 : Int) :
    sq (sum2 w1 w2) - sqSum2 w1 w2 = 2 * (w1 * w2) := by
  unfold sum2 sqSum2 sq
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm w2 w1]
  rw [← Int.add_assoc (w1 * w1 + w1 * w2) (w1 * w2) (w2 * w2)]
  rw [Int.add_assoc (w1 * w1) (w1 * w2) (w1 * w2)]
  rw [Int.add_comm (w1 * w1) (w1 * w2 + w1 * w2)]
  rw [Int.add_assoc (w1 * w2 + w1 * w2) (w1 * w1) (w2 * w2)]
  rw [Int.add_sub_cancel, Int.two_mul]

theorem ess2_upper_identity (w1 w2 : Int) :
    2 * sqSum2 w1 w2 - sq (sum2 w1 w2) = sq (w1 - w2) := by
  have hs : sq (sum2 w1 w2) = sqSum2 w1 w2 + 2 * (w1 * w2) :=
    sub_to_add (ess2_lower_identity w1 w2)
  rw [hs, Int.two_mul (sqSum2 w1 w2), add_sub_left_eq]
  rw [pair_sq_expand]
  rfl

theorem ess2_upper_bound (w1 w2 : Int) :
    sq (sum2 w1 w2) <= 2 * sqSum2 w1 w2 := by
  have h : 0 <= 2 * sqSum2 w1 w2 - sq (sum2 w1 w2) := by
    rw [ess2_upper_identity]
    exact sq_nonneg (w1 - w2)
  exact Int.sub_nonneg.mp h

theorem ess2_upper_attained (w : Int) :
    sq (sum2 w w) = 2 * sqSum2 w w := by
  have h := ess2_upper_identity w w
  unfold sq at h
  rw [Int.sub_self, Int.zero_mul] at h
  exact (Int.sub_eq_zero.mp h).symm

theorem ess2_lower_bound {w1 w2 : Int} (h1 : 0 <= w1) (h2 : 0 <= w2) :
    sqSum2 w1 w2 <= sq (sum2 w1 w2) := by
  have h : 0 <= sq (sum2 w1 w2) - sqSum2 w1 w2 := by
    rw [ess2_lower_identity]
    exact Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (Int.mul_nonneg h1 h2)
  exact Int.sub_nonneg.mp h

theorem ess2_lower_attained_left (w : Int) :
    sq (sum2 w 0) = sqSum2 w 0 := by
  have h := ess2_lower_identity w 0
  rw [Int.mul_zero, Int.mul_zero] at h
  exact Int.sub_eq_zero.mp h

theorem ess2_lower_attained_right (w : Int) :
    sq (sum2 0 w) = sqSum2 0 w := by
  have h := ess2_lower_identity 0 w
  rw [Int.zero_mul, Int.mul_zero] at h
  exact Int.sub_eq_zero.mp h

theorem ess3_lower_identity (w1 w2 w3 : Int) :
    sq (sum3 w1 w2 w3) - sqSum3 w1 w2 w3 = 2 * (w1 * w2 + w2 * w3 + w3 * w1) := by
  unfold sum3 sqSum3 sq
  have hs1 : (w1 + w2 + w3) * (w1 + w2 + w3) =
      (w1 + w2) * (w1 + w2) + 2 * ((w1 + w2) * w3) + w3 * w3 := by
    rw [Int.add_mul (w1 + w2) w3 (w1 + w2 + w3)]
    rw [Int.mul_add (w1 + w2) (w1 + w2) w3, Int.mul_add w3 (w1 + w2) w3]
    rw [Int.mul_comm w3 (w1 + w2), Int.two_mul ((w1 + w2) * w3)]
    rw [← Int.add_assoc ((w1 + w2) * (w1 + w2) + (w1 + w2) * w3) ((w1 + w2) * w3) (w3 * w3)]
    rw [Int.add_assoc ((w1 + w2) * (w1 + w2)) ((w1 + w2) * w3) ((w1 + w2) * w3)]
  rw [hs1]
  have hs2 : (w1 + w2) * (w1 + w2) = w1 * w1 + w2 * w2 + 2 * (w1 * w2) := by
    have h := ess2_lower_identity w1 w2
    unfold sq sum2 sqSum2 at h
    exact sub_to_add h
  rw [hs2]
  rw [Int.add_assoc (w1 * w1 + w2 * w2) (2 * (w1 * w2)) (2 * ((w1 + w2) * w3))]
  rw [Int.add_assoc (w1 * w1 + w2 * w2) (2 * (w1 * w2) + 2 * ((w1 + w2) * w3)) (w3 * w3)]
  rw [Int.add_comm (2 * (w1 * w2) + 2 * ((w1 + w2) * w3)) (w3 * w3)]
  rw [← Int.add_assoc (w1 * w1 + w2 * w2) (w3 * w3)]
  rw [Int.add_comm (w1 * w1 + w2 * w2 + w3 * w3) (2 * (w1 * w2) + 2 * ((w1 + w2) * w3))]
  rw [Int.add_sub_cancel, ← Int.mul_add 2 (w1 * w2) ((w1 + w2) * w3)]
  rw [Int.add_mul w1 w2 w3, Int.mul_comm w1 w3, Int.add_comm (w3 * w1) (w2 * w3), ← Int.add_assoc (w1 * w2) (w2 * w3) (w3 * w1)]

theorem ess3_lower_bound {w1 w2 w3 : Int} (h1 : 0 <= w1) (h2 : 0 <= w2) (h3 : 0 <= w3) :
    sqSum3 w1 w2 w3 <= sq (sum3 w1 w2 w3) := by
  have h : 0 <= sq (sum3 w1 w2 w3) - sqSum3 w1 w2 w3 := by
    rw [ess3_lower_identity]
    have h12 := Int.mul_nonneg h1 h2
    have h23 := Int.mul_nonneg h2 h3
    have h31 := Int.mul_nonneg h3 h1
    exact Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (Int.add_nonneg (Int.add_nonneg h12 h23) h31)
  exact Int.sub_nonneg.mp h

theorem ess3_upper_identity (w1 w2 w3 : Int) :
    3 * sqSum3 w1 w2 w3 - sq (sum3 w1 w2 w3) =
      sq (w1 - w2) + sq (w2 - w3) + sq (w3 - w1) := by
  have hs : sq (sum3 w1 w2 w3) = sqSum3 w1 w2 w3 + 2 * (w1 * w2 + w2 * w3 + w3 * w1) :=
    sub_to_add (ess3_lower_identity w1 w2 w3)
  have h3m : 3 * sqSum3 w1 w2 w3 = sqSum3 w1 w2 w3 + 2 * sqSum3 w1 w2 w3 := by
    have h3 : (1 : Int) + 2 = 3 := rfl
    rw [← h3, Int.add_mul, Int.one_mul]
  rw [hs, h3m, add_sub_left_eq]
  rw [pair_sq_expand w1 w2, pair_sq_expand w2 w3, pair_sq_expand w3 w1]
  rw [sub_add_sub, sub_add_sub]
  rw [cyclic_pair_sum (sq w1) (sq w2) (sq w3)]
  rw [← Int.mul_add 2 (w1 * w2) (w2 * w3), ← Int.mul_add 2 (w1 * w2 + w2 * w3) (w3 * w1)]
  rfl

theorem ess3_upper_bound (w1 w2 w3 : Int) :
    sq (sum3 w1 w2 w3) <= 3 * sqSum3 w1 w2 w3 := by
  have h : 0 <= 3 * sqSum3 w1 w2 w3 - sq (sum3 w1 w2 w3) := by
    rw [ess3_upper_identity]
    exact Int.add_nonneg (Int.add_nonneg (sq_nonneg (w1 - w2)) (sq_nonneg (w2 - w3))) (sq_nonneg (w3 - w1))
  exact Int.sub_nonneg.mp h

theorem ess3_upper_attained (w : Int) :
    sq (sum3 w w w) = 3 * sqSum3 w w w := by
  have h := ess3_upper_identity w w w
  unfold sq at h
  rw [Int.sub_self, Int.zero_mul, Int.add_zero, Int.add_zero] at h
  exact (Int.sub_eq_zero.mp h).symm

theorem ess3_lower_attained_first (w : Int) :
    sq (sum3 w 0 0) = sqSum3 w 0 0 := by
  have h := ess3_lower_identity w 0 0
  rw [Int.mul_zero, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero, Int.mul_zero] at h
  exact Int.sub_eq_zero.mp h

theorem ess3_lower_attained_second (w : Int) :
    sq (sum3 0 w 0) = sqSum3 0 w 0 := by
  have h := ess3_lower_identity 0 w 0
  rw [Int.zero_mul, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero, Int.mul_zero] at h
  exact Int.sub_eq_zero.mp h

theorem temper_increment_nonneg {g1 g2 : Int} (h : g1 <= g2) : 0 <= g2 - g1 :=
  Int.sub_nonneg.mpr h

theorem temper_telescoping (g0 g1 g2 g3 : Int) :
    (g1 - g0) + (g2 - g1) + (g3 - g2) = g3 - g0 := by
  rw [sub_chain g0 g1 g2, sub_chain g0 g2 g3]

end SmcEssTemperingBounds
