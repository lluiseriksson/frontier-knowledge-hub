/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11105
  Krzysztof Krenc — Total Variation Surface Sensitivity & Binary Contradiction Bounds
  (20 theorems, Init-only).
-/

namespace LmTvConsistencyContradiction

def tvOrdered (p1 p2 q1 q2 : Int) : Int := (q1 - p1) + (p2 - q2)

def crSlack (cmin cmax : Int) : Int := (cmin + cmax) - cmax

def ssPairScale (n : Int) : Int := n * (n - 1)

theorem tvOrdered_diag (p1 p2 : Int) : tvOrdered p1 p2 p1 p2 = 0 := by
  unfold tvOrdered
  rw [Int.sub_self, Int.sub_self, Int.add_zero]

theorem tvOrdered_antisymm (p1 p2 q1 q2 : Int) :
    tvOrdered q1 q2 p1 p2 = -(tvOrdered p1 p2 q1 q2) := by
  unfold tvOrdered
  rw [@Int.neg_add (q1 - p1) (p2 - q2), @Int.neg_sub q1 p1, @Int.neg_sub p2 q2]

theorem tvOrdered_probSum {p1 p2 q1 q2 m : Int} (hp : p1 + p2 = m) (hq : q1 + q2 = m) :
    tvOrdered p1 p2 q1 q2 = 2 * (q1 - p1) := by
  unfold tvOrdered
  have hq2 : q2 = m - q1 := by rw [<- hq, Int.add_comm q1 q2, Int.add_sub_cancel]
  have hp2 : p2 = m - p1 := by rw [<- hp, Int.add_comm p1 p2, Int.add_sub_cancel]
  have h1 : p2 - q2 = q1 - p1 := by
    rw [hp2, hq2]
    rw [@Int.sub_eq_add_neg m p1, @Int.sub_eq_add_neg m q1]
    rw [@Int.sub_eq_add_neg (m + -p1) (m + -q1), @Int.neg_add m (-q1), Int.neg_neg]
    rw [Int.add_comm m (-p1), Int.add_assoc (-p1) m (-m + q1), <- Int.add_assoc m (-m) q1]
    rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-p1) q1, <- @Int.sub_eq_add_neg q1 p1]
  rw [h1, Int.two_mul (q1 - p1)]

theorem tvOrdered_probSum_snd {p1 p2 q1 q2 m : Int} (hp : p1 + p2 = m) (hq : q1 + q2 = m) :
    tvOrdered p1 p2 q1 q2 = 2 * (p2 - q2) := by
  unfold tvOrdered
  have hq1 : q1 = m - q2 := by rw [<- hq, Int.add_sub_cancel]
  have hp1 : p1 = m - p2 := by rw [<- hp, Int.add_sub_cancel]
  have h1 : q1 - p1 = p2 - q2 := by
    rw [hq1, hp1]
    rw [@Int.sub_eq_add_neg m q2, @Int.sub_eq_add_neg m p2]
    rw [@Int.sub_eq_add_neg (m + -q2) (m + -p2), @Int.neg_add m (-p2), Int.neg_neg]
    rw [Int.add_comm m (-q2), Int.add_assoc (-q2) m (-m + p2), <- Int.add_assoc m (-m) p2]
    rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-q2) p2, <- @Int.sub_eq_add_neg p2 q2]
  rw [h1, Int.two_mul (p2 - q2)]

theorem tvOrdered_nonneg {p1 p2 q1 q2 m : Int}
    (hp : p1 + p2 = m) (hq : q1 + q2 = m) (hle : p1 <= q1) :
    0 <= tvOrdered p1 p2 q1 q2 := by
  rw [tvOrdered_probSum hp hq]
  exact Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.sub_nonneg_of_le hle)

theorem tvOrdered_le_two_m {p1 p2 q1 q2 m : Int}
    (hp : p1 + p2 = m) (hq : q1 + q2 = m) (hp1 : 0 <= p1) (hq1 : q1 <= m) :
    tvOrdered p1 p2 q1 q2 <= 2 * m := by
  rw [tvOrdered_probSum hp hq]
  have hdiff : q1 - p1 <= m := by
    have h1 := Int.sub_le_sub hq1 hp1
    rw [Int.sub_zero] at h1
    exact h1
  exact Int.mul_le_mul_of_nonneg_left hdiff (by decide : (0 : Int) <= 2)

theorem tvOrdered_triangle_eq (p1 p2 q1 q2 r1 r2 : Int) :
    tvOrdered p1 p2 q1 q2 + tvOrdered q1 q2 r1 r2 = tvOrdered p1 p2 r1 r2 := by
  unfold tvOrdered
  have hc : forall a b c : Int, (b - a) + (c - b) = c - a := by
    intro a b c
    rw [@Int.sub_eq_add_neg b a, @Int.sub_eq_add_neg c b, Int.add_comm b (-a)]
    rw [Int.add_assoc (-a) b (c + -b), Int.add_comm c (-b), <- Int.add_assoc b (-b) c]
    rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-a) c, <- @Int.sub_eq_add_neg c a]
  rw [Int.add_assoc (q1 - p1) (p2 - q2) ((r1 - q1) + (q2 - r2))]
  rw [Int.add_comm (p2 - q2) ((r1 - q1) + (q2 - r2))]
  rw [Int.add_assoc (r1 - q1) (q2 - r2) (p2 - q2), hc r2 q2 p2]
  rw [<- Int.add_assoc (q1 - p1) (r1 - q1) (p2 - r2), hc p1 q1 r1]

theorem crSlack_eq_min (cmin cmax : Int) : crSlack cmin cmax = cmin := by
  unfold crSlack
  exact Int.add_sub_cancel cmin cmax

theorem crSlack_zero (cmax : Int) : crSlack 0 cmax = 0 :=
  crSlack_eq_min 0 cmax

theorem crSlack_double_le_n {cmin cmax : Int} (h : cmin <= cmax) :
    2 * crSlack cmin cmax <= cmin + cmax := by
  rw [crSlack_eq_min, Int.two_mul]
  exact Int.add_le_add_left h cmin

theorem crSlack_nonneg {cmin cmax : Int} (hc : 0 <= cmin) : 0 <= crSlack cmin cmax := by
  rw [crSlack_eq_min]
  exact hc

theorem crSlack_eq_half_at_tie (c : Int) : 2 * crSlack c c = c + c := by
  rw [crSlack_eq_min, Int.two_mul]

theorem ssPairScale_zero : ssPairScale 0 = 0 := rfl

theorem ssPairScale_one : ssPairScale 1 = 0 := by
  unfold ssPairScale
  rw [Int.sub_self, Int.mul_zero]

theorem ssPairScale_two : ssPairScale 2 = 2 := by decide

theorem ssPairScale_step (n : Int) : ssPairScale (n + 1) - ssPairScale n = 2 * n := by
  unfold ssPairScale
  rw [Int.add_sub_cancel, Int.add_mul n 1 n, Int.one_mul, Int.mul_sub n n 1, Int.mul_one]
  rw [@Int.sub_eq_add_neg (n * n) n, @Int.sub_eq_add_neg (n * n + n) (n * n + -n)]
  rw [@Int.neg_add (n * n) (-n), Int.neg_neg]
  rw [Int.add_comm (n * n) n, Int.add_assoc n (n * n) (-(n * n) + n)]
  rw [<- Int.add_assoc (n * n) (-(n * n)) n, Int.add_right_neg, Int.zero_add, <- Int.two_mul n]

theorem ssPairScale_nonneg {n : Int} (hn : 1 <= n) : 0 <= ssPairScale n := by
  unfold ssPairScale
  exact Int.mul_nonneg (Int.le_trans (by decide : (0 : Int) <= 1) hn) (Int.sub_nonneg_of_le hn)

theorem ssPairScale_mono {n1 n2 : Int} (h1 : 1 <= n1) (h12 : n1 <= n2) :
    ssPairScale n1 <= ssPairScale n2 := by
  unfold ssPairScale
  have h1s : 0 <= n1 - 1 := Int.sub_nonneg_of_le h1
  have h2p : 0 <= n2 := Int.le_trans (Int.le_trans (by decide : (0 : Int) <= 1) h1) h12
  exact Int.mul_le_mul h12 (Int.sub_le_sub_right h12 1) h1s h2p

theorem tvOrdered_zero_swap (p1 p2 q1 q2 : Int) :
    tvOrdered p1 p2 q1 q2 + tvOrdered q1 q2 p1 p2 = 0 := by
  rw [tvOrdered_antisymm p1 p2 q1 q2, Int.add_right_neg]

theorem ssPairScale_expand (n : Int) : ssPairScale n = n * n - n := by
  unfold ssPairScale
  rw [Int.mul_sub n n 1, Int.mul_one]

end LmTvConsistencyContradiction
