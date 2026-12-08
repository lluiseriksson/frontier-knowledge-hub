/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11150
  Reusens, Goethals, Dens & Martens — Agentic Demand Curve Slutsky-Signed Pairwise Bounds
  (20 theorems, Init-only).
-/

namespace AgenticDemandCurveAntitonicity

def revGap (p1 q1 p2 q2 : Int) : Int := p2 * q2 - p1 * q1

def lawProd (p1 q1 p2 q2 : Int) : Int := (p2 - p1) * (q2 - q1)

theorem lawProd_nonpos {p1 q1 p2 q2 : Int} (hp : p1 <= p2) (hq : q2 <= q1) :
    lawProd p1 q1 p2 q2 <= 0 := by
  unfold lawProd
  have hneg : 0 <= -((p2 - p1) * (q2 - q1)) := by
    rw [<- Int.mul_neg (p2 - p1) (q2 - q1), @Int.neg_sub q2 q1]
    exact Int.mul_nonneg (Int.sub_nonneg_of_le hp) (Int.sub_nonneg_of_le hq)
  have hle := Int.neg_le_neg hneg
  rw [Int.neg_zero, Int.neg_neg] at hle
  exact hle

theorem lawProd_zero_eq_p (p q1 q2 : Int) : lawProd p q1 p q2 = 0 := by
  unfold lawProd
  rw [Int.sub_self, Int.zero_mul]

theorem lawProd_zero_eq_q (p1 p2 q : Int) : lawProd p1 q p2 q = 0 := by
  unfold lawProd
  rw [Int.sub_self, Int.mul_zero]

theorem lawProd_swap (p1 q1 p2 q2 : Int) : lawProd p2 q2 p1 q1 = lawProd p1 q1 p2 q2 := by
  unfold lawProd
  rw [<- @Int.neg_sub p2 p1, <- @Int.neg_sub q2 q1, Int.neg_mul_neg]

theorem lawProd_shift (p1 q1 p2 q2 dp dq : Int) :
    lawProd (p1 + dp) (q1 + dq) (p2 + dp) (q2 + dq) = lawProd p1 q1 p2 q2 := by
  unfold lawProd
  rw [Int.add_sub_add_right, Int.add_sub_add_right]

theorem lawProd_scale_p (k p1 q1 p2 q2 : Int) :
    lawProd (k * p1) q1 (k * p2) q2 = k * lawProd p1 q1 p2 q2 := by
  unfold lawProd
  rw [<- Int.mul_sub k p2 p1, Int.mul_assoc k (p2 - p1) (q2 - q1)]

theorem lawProd_scale_q (k p1 q1 p2 q2 : Int) :
    lawProd p1 (k * q1) p2 (k * q2) = k * lawProd p1 q1 p2 q2 := by
  unfold lawProd
  rw [<- Int.mul_sub k q2 q1, <- Int.mul_assoc (p2 - p1) k (q2 - q1)]
  rw [Int.mul_comm (p2 - p1) k, Int.mul_assoc k (p2 - p1) (q2 - q1)]

theorem revGap_decomp (p1 q1 p2 q2 : Int) :
    revGap p1 q1 p2 q2 = (p2 - p1) * q2 + p1 * (q2 - q1) := by
  unfold revGap
  rw [Int.sub_mul p2 p1 q2, Int.mul_sub p1 q2 q1]
  rw [@Int.sub_eq_add_neg (p2 * q2) (p1 * q2), @Int.sub_eq_add_neg (p1 * q2) (p1 * q1)]
  rw [Int.add_assoc (p2 * q2) (-(p1 * q2)) (p1 * q2 + -(p1 * q1))]
  rw [<- Int.add_assoc (-(p1 * q2)) (p1 * q2) (-(p1 * q1)), Int.add_left_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (p2 * q2) (p1 * q1)]

theorem revGap_self (p q : Int) : revGap p q p q = 0 := by
  unfold revGap
  exact Int.sub_self (p * q)

theorem revGap_antisym (p1 q1 p2 q2 : Int) : revGap p2 q2 p1 q1 = -(revGap p1 q1 p2 q2) := by
  unfold revGap
  rw [<- @Int.neg_sub (p2 * q2) (p1 * q1)]

theorem revGap_const_q (p1 p2 q : Int) : revGap p1 q p2 q = (p2 - p1) * q := by
  rw [revGap_decomp, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem revGap_const_p (p q1 q2 : Int) : revGap p q1 p q2 = p * (q2 - q1) := by
  rw [revGap_decomp, Int.sub_self, Int.zero_mul, Int.zero_add]

theorem revGap_const_q_mono {p1 p2 q : Int} (hp : p1 <= p2) (hq : 0 <= q) :
    0 <= revGap p1 q p2 q := by
  rw [revGap_const_q]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hp) hq

theorem revGap_scale_p (k p1 q1 p2 q2 : Int) :
    revGap (k * p1) q1 (k * p2) q2 = k * revGap p1 q1 p2 q2 := by
  unfold revGap
  rw [Int.mul_assoc k p2 q2, Int.mul_assoc k p1 q1, <- Int.mul_sub k (p2 * q2) (p1 * q1)]

theorem revGap_scale_q (k p1 q1 p2 q2 : Int) :
    revGap p1 (k * q1) p2 (k * q2) = k * revGap p1 q1 p2 q2 := by
  unfold revGap
  rw [<- Int.mul_assoc p2 k q2, Int.mul_comm p2 k, Int.mul_assoc k p2 q2]
  rw [<- Int.mul_assoc p1 k q1, Int.mul_comm p1 k, Int.mul_assoc k p1 q1]
  rw [<- Int.mul_sub k (p2 * q2) (p1 * q1)]

theorem revGap_trans (p1 q1 p2 q2 p3 q3 : Int) :
    revGap p1 q1 p2 q2 + revGap p2 q2 p3 q3 = revGap p1 q1 p3 q3 := by
  unfold revGap
  rw [Int.add_comm (p2 * q2 - p1 * q1) (p3 * q3 - p2 * q2)]
  rw [@Int.sub_eq_add_neg (p3 * q3) (p2 * q2), @Int.sub_eq_add_neg (p2 * q2) (p1 * q1)]
  rw [Int.add_assoc (p3 * q3) (-(p2 * q2)) (p2 * q2 + -(p1 * q1))]
  rw [<- Int.add_assoc (-(p2 * q2)) (p2 * q2) (-(p1 * q1)), Int.add_left_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (p3 * q3) (p1 * q1)]

theorem lawProd_sample : lawProd 1 10 2 8 = -2 := by decide

theorem lawProd_flat_sample : lawProd 2 9 3 9 = 0 := rfl

theorem revGap_sample : revGap 1 10 4 3 = 2 := rfl

theorem revGap_drop_sample : revGap 2 9 4 3 = -6 := by decide

end AgenticDemandCurveAntitonicity
