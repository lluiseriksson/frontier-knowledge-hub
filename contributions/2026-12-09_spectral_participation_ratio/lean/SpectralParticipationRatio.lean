/-
  arXiv:2612.10737 — Spectral Participation Ratio Bounds & Scale Invariance Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SpectralParticipationRatio

def sq (x : Int) : Int := x * x
def prNum2 (l1 l2 : Int) : Int := sq (l1 + l2)
def prDen2 (l1 l2 : Int) : Int := sq l1 + sq l2
def prNum3 (l1 l2 l3 : Int) : Int := sq (l1 + l2 + l3)
def prDen3 (l1 l2 l3 : Int) : Int := sq l1 + sq l2 + sq l3

theorem sq_nonneg (x : Int) : 0 <= sq x := by
  unfold sq
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

private theorem sub_to_add {a b c : Int} (h : a - b = c) : a = b + c := by
  have h2 : b + (a - b) = a := by
    rw [Int.sub_eq_add_neg, Int.add_comm a (-b), ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  rw [← h2, h]

private theorem add_sub_left_eq (x y z : Int) : (x + y) - (x + z) = y - z := by
  rw [Int.add_comm x y, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc y x (-x + -z), ← Int.add_assoc x (-x) (-z), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg]

private theorem pair_sq_expand (x y : Int) :
    sq (x - y) = (sq x + sq y) - 2 * (x * y) := by
  unfold sq
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
  rw [Int.two_mul (x * y), Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc (x * x) (-(x * y)) (-(x * y) + y * y), ← Int.add_assoc (-(x * y)) (-(x * y)) (y * y)]
  rw [Int.add_comm (-(x * y) + -(x * y)) (y * y), ← Int.add_assoc (x * x) (y * y) (-(x * y) + -(x * y))]
  have hneg : -(x * y) + -(x * y) = -(x * y + x * y) := (Int.neg_add).symm
  rw [hneg]

private theorem sub_add_sub (p q u v : Int) :
    (p - u) + (q - v) = (p + q) - (u + v) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc p (-u) (q + -v), Int.add_comm (-u) (q + -v)]
  rw [Int.add_assoc q (-v) (-u), ← Int.add_assoc p q (-v + -u)]
  rw [Int.add_comm (-v) (-u)]

private theorem cyclic_pair_sum (a b c : Int) :
    (a + b) + (b + c) + (c + a) = 2 * (a + b + c) := by
  rw [Int.two_mul]
  rw [Int.add_assoc (a + b) (b + c) (c + a), Int.add_comm (b + c) (c + a)]
  rw [Int.add_assoc c a (b + c), ← Int.add_assoc (a + b) c (a + (b + c)), ← Int.add_assoc a b c]

theorem pr2_lower_identity (l1 l2 : Int) :
    prNum2 l1 l2 - prDen2 l1 l2 = 2 * (l1 * l2) := by
  unfold prNum2 prDen2 sq
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm l2 l1]
  rw [← Int.add_assoc (l1 * l1 + l1 * l2) (l1 * l2) (l2 * l2)]
  rw [Int.add_assoc (l1 * l1) (l1 * l2) (l1 * l2), Int.add_comm (l1 * l1) (l1 * l2 + l1 * l2)]
  rw [Int.add_assoc (l1 * l2 + l1 * l2) (l1 * l1) (l2 * l2), Int.add_sub_cancel, Int.two_mul]

theorem pr2_upper_identity (l1 l2 : Int) :
    2 * prDen2 l1 l2 - prNum2 l1 l2 = sq (l1 - l2) := by
  have hs : prNum2 l1 l2 = prDen2 l1 l2 + 2 * (l1 * l2) := sub_to_add (pr2_lower_identity l1 l2)
  rw [hs, Int.two_mul (prDen2 l1 l2), add_sub_left_eq, pair_sq_expand]
  rfl

theorem pr2_le_two (l1 l2 : Int) : prNum2 l1 l2 <= 2 * prDen2 l1 l2 := by
  have h : 0 <= 2 * prDen2 l1 l2 - prNum2 l1 l2 := by
    rw [pr2_upper_identity]; exact sq_nonneg (l1 - l2)
  exact Int.sub_nonneg.mp h

theorem pr2_ge_one {l1 l2 : Int} (h1 : 0 <= l1) (h2 : 0 <= l2) :
    prDen2 l1 l2 <= prNum2 l1 l2 := by
  have h : 0 <= prNum2 l1 l2 - prDen2 l1 l2 := by
    rw [pr2_lower_identity]
    exact Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.mul_nonneg h1 h2)
  exact Int.sub_nonneg.mp h

theorem pr2_isotropic (l : Int) : prNum2 l l = 2 * prDen2 l l := by
  have h := pr2_upper_identity l l
  unfold sq at h
  rw [Int.sub_self, Int.zero_mul] at h
  exact (Int.sub_eq_zero.mp h).symm

theorem pr2_rank_one_left (l : Int) : prNum2 l 0 = prDen2 l 0 := by
  have h := pr2_lower_identity l 0
  rw [Int.mul_zero, Int.mul_zero] at h
  exact Int.sub_eq_zero.mp h

theorem pr2_rank_one_right (l : Int) : prNum2 0 l = prDen2 0 l := by
  have h := pr2_lower_identity 0 l
  rw [Int.zero_mul, Int.mul_zero] at h
  exact Int.sub_eq_zero.mp h

theorem pr2_symm (l1 l2 : Int) : prNum2 l1 l2 = prNum2 l2 l1 := by
  unfold prNum2; rw [Int.add_comm l1 l2]

theorem pr2_den_symm (l1 l2 : Int) : prDen2 l1 l2 = prDen2 l2 l1 :=
  Int.add_comm (sq l1) (sq l2)

theorem pr3_lower_identity (l1 l2 l3 : Int) :
    prNum3 l1 l2 l3 - prDen3 l1 l2 l3 = 2 * (l1 * l2 + l2 * l3 + l3 * l1) := by
  unfold prNum3 prDen3 sq
  have hs1 : (l1 + l2 + l3) * (l1 + l2 + l3) =
      (l1 + l2) * (l1 + l2) + 2 * ((l1 + l2) * l3) + l3 * l3 := by
    rw [Int.add_mul (l1 + l2) l3 (l1 + l2 + l3)]
    rw [Int.mul_add (l1 + l2) (l1 + l2) l3, Int.mul_add l3 (l1 + l2) l3]
    rw [Int.mul_comm l3 (l1 + l2), Int.two_mul ((l1 + l2) * l3)]
    rw [← Int.add_assoc ((l1 + l2) * (l1 + l2) + (l1 + l2) * l3) ((l1 + l2) * l3) (l3 * l3)]
    rw [Int.add_assoc ((l1 + l2) * (l1 + l2)) ((l1 + l2) * l3) ((l1 + l2) * l3)]
  have hs2 : (l1 + l2) * (l1 + l2) = l1 * l1 + l2 * l2 + 2 * (l1 * l2) := by
    have h := pr2_lower_identity l1 l2
    unfold prNum2 prDen2 sq at h
    exact sub_to_add h
  rw [hs1, hs2]
  rw [Int.add_assoc (l1 * l1 + l2 * l2) (2 * (l1 * l2)) (2 * ((l1 + l2) * l3))]
  rw [Int.add_assoc (l1 * l1 + l2 * l2) (2 * (l1 * l2) + 2 * ((l1 + l2) * l3)) (l3 * l3)]
  rw [Int.add_comm (2 * (l1 * l2) + 2 * ((l1 + l2) * l3)) (l3 * l3)]
  rw [← Int.add_assoc (l1 * l1 + l2 * l2) (l3 * l3)]
  rw [Int.add_comm (l1 * l1 + l2 * l2 + l3 * l3) (2 * (l1 * l2) + 2 * ((l1 + l2) * l3))]
  rw [Int.add_sub_cancel, ← Int.mul_add 2 (l1 * l2) ((l1 + l2) * l3)]
  rw [Int.add_mul l1 l2 l3, Int.mul_comm l1 l3, Int.add_comm (l3 * l1) (l2 * l3)]
  rw [← Int.add_assoc (l1 * l2) (l2 * l3) (l3 * l1)]

theorem pr3_ge_one {l1 l2 l3 : Int} (h1 : 0 <= l1) (h2 : 0 <= l2) (h3 : 0 <= l3) :
    prDen3 l1 l2 l3 <= prNum3 l1 l2 l3 := by
  have h : 0 <= prNum3 l1 l2 l3 - prDen3 l1 l2 l3 := by
    rw [pr3_lower_identity]
    exact Int.mul_nonneg (by decide : (0 : Int) <= 2)
      (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg h1 h2) (Int.mul_nonneg h2 h3)) (Int.mul_nonneg h3 h1))
  exact Int.sub_nonneg.mp h

theorem pr3_upper_identity (l1 l2 l3 : Int) :
    3 * prDen3 l1 l2 l3 - prNum3 l1 l2 l3 =
      sq (l1 - l2) + sq (l2 - l3) + sq (l3 - l1) := by
  have hs : prNum3 l1 l2 l3 = prDen3 l1 l2 l3 + 2 * (l1 * l2 + l2 * l3 + l3 * l1) :=
    sub_to_add (pr3_lower_identity l1 l2 l3)
  have h3m : 3 * prDen3 l1 l2 l3 = prDen3 l1 l2 l3 + 2 * prDen3 l1 l2 l3 := by
    have h3 : (1 : Int) + 2 = 3 := rfl
    rw [← h3, Int.add_mul, Int.one_mul]
  rw [hs, h3m, add_sub_left_eq]
  rw [pair_sq_expand l1 l2, pair_sq_expand l2 l3, pair_sq_expand l3 l1]
  rw [sub_add_sub, sub_add_sub, cyclic_pair_sum (sq l1) (sq l2) (sq l3)]
  rw [← Int.mul_add 2 (l1 * l2) (l2 * l3), ← Int.mul_add 2 (l1 * l2 + l2 * l3) (l3 * l1)]
  rfl

theorem pr3_le_three (l1 l2 l3 : Int) : prNum3 l1 l2 l3 <= 3 * prDen3 l1 l2 l3 := by
  have h : 0 <= 3 * prDen3 l1 l2 l3 - prNum3 l1 l2 l3 := by
    rw [pr3_upper_identity]
    exact Int.add_nonneg (Int.add_nonneg (sq_nonneg (l1 - l2)) (sq_nonneg (l2 - l3))) (sq_nonneg (l3 - l1))
  exact Int.sub_nonneg.mp h

theorem pr3_isotropic (l : Int) : prNum3 l l l = 3 * prDen3 l l l := by
  have h := pr3_upper_identity l l l
  unfold sq at h
  rw [Int.sub_self, Int.mul_zero, Int.add_zero, Int.add_zero] at h
  exact (Int.sub_eq_zero.mp h).symm

theorem pr3_rank_one (l : Int) : prNum3 l 0 0 = prDen3 l 0 0 := by
  have h := pr3_lower_identity l 0 0
  rw [Int.mul_zero l, Int.zero_mul 0, Int.zero_mul l, Int.add_zero, Int.add_zero, Int.mul_zero 2] at h
  exact Int.sub_eq_zero.mp h

theorem pr3_rank_one_second (l : Int) : prNum3 0 l 0 = prDen3 0 l 0 := by
  have h := pr3_lower_identity 0 l 0
  rw [Int.zero_mul l, Int.mul_zero l, Int.zero_mul 0, Int.add_zero, Int.add_zero, Int.mul_zero 2] at h
  exact Int.sub_eq_zero.mp h

theorem pr2_num_scale (k l1 l2 : Int) : prNum2 (k * l1) (k * l2) = (k * k) * prNum2 l1 l2 := by
  unfold prNum2 sq
  rw [← Int.mul_add k l1 l2]
  rw [Int.mul_assoc k (l1 + l2) (k * (l1 + l2)), Int.mul_comm (l1 + l2) (k * (l1 + l2))]
  rw [Int.mul_assoc k (l1 + l2) (l1 + l2), ← Int.mul_assoc k k ((l1 + l2) * (l1 + l2))]

theorem pr2_den_scale (k l1 l2 : Int) : prDen2 (k * l1) (k * l2) = (k * k) * prDen2 l1 l2 := by
  unfold prDen2 sq
  have hs : ∀ a : Int, (k * a) * (k * a) = (k * k) * (a * a) := by
    intro a
    rw [Int.mul_assoc k a (k * a), Int.mul_comm a (k * a), Int.mul_assoc k a a, ← Int.mul_assoc k k (a * a)]
  rw [hs l1, hs l2, Int.mul_add]

theorem pr3_den_nonneg (l1 l2 l3 : Int) : 0 <= prDen3 l1 l2 l3 :=
  Int.add_nonneg (Int.add_nonneg (sq_nonneg l1) (sq_nonneg l2)) (sq_nonneg l3)

end SpectralParticipationRatio
