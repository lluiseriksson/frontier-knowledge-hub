/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11104
  Rohit Ravi — WAG Kinetic Discrimination Error Bound & Kirchhoff Flux Conservation
  (20 theorems, Init-only).
-/

namespace KineticDiscriminationWagCost

def wagNum (k0 w : Int) : Int := k0 + w

def wagDen (a k0 w : Int) : Int := a * k0 + w

def kirchDiv2 (f12 f21 : Int) : Int := f12 - f21

theorem wag_gap_lower (a k0 w : Int) : a * wagNum k0 w - wagDen a k0 w = (a - 1) * w := by
  unfold wagNum wagDen
  rw [Int.mul_add a k0 w, Int.sub_mul a 1 w, Int.one_mul w]
  rw [@Int.sub_eq_add_neg (a * k0 + a * w) (a * k0 + w), @Int.neg_add (a * k0) w]
  rw [Int.add_assoc (a * k0) (a * w) (-(a * k0) + -w), Int.add_comm (a * w) (-(a * k0) + -w)]
  rw [Int.add_assoc (-(a * k0)) (-w) (a * w), Int.add_comm (-w) (a * w)]
  rw [<- Int.add_assoc (a * k0) (-(a * k0)) (a * w + -w), Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (a * w) w]

theorem wag_gap_upper (a k0 w : Int) : wagDen a k0 w - wagNum k0 w = (a - 1) * k0 := by
  unfold wagNum wagDen
  rw [@Int.sub_eq_add_neg (a * k0 + w) (k0 + w), @Int.neg_add k0 w]
  rw [Int.add_assoc (a * k0) w (-k0 + -w), Int.add_comm (-k0) (-w)]
  rw [<- Int.add_assoc w (-w) (-k0), Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (a * k0) k0, Int.sub_mul a 1 k0, Int.one_mul]

theorem wag_gt_inv_a {a k0 w : Int} (ha : 1 < a) (hw : 0 < w) : wagDen a k0 w < a * wagNum k0 w := by
  have hp : 0 < a * wagNum k0 w - wagDen a k0 w := by
    rw [wag_gap_lower]
    exact Int.mul_pos (Int.sub_pos_of_lt ha) hw
  have h1 := Int.add_lt_add_right hp (wagDen a k0 w)
  rw [Int.zero_add, Int.sub_add_cancel] at h1
  exact h1

theorem wag_ge_inv_a {a k0 w : Int} (ha : 1 <= a) (hw : 0 <= w) : wagDen a k0 w <= a * wagNum k0 w := by
  apply Int.le_of_sub_nonneg
  rw [wag_gap_lower]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le ha) hw

theorem wag_le_one {a k0 w : Int} (ha : 1 <= a) (hk : 0 <= k0) : wagNum k0 w <= wagDen a k0 w := by
  apply Int.le_of_sub_nonneg
  rw [wag_gap_upper]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le ha) hk

theorem wag_lt_one {a k0 w : Int} (ha : 1 < a) (hk : 0 < k0) : wagNum k0 w < wagDen a k0 w := by
  have hp : 0 < wagDen a k0 w - wagNum k0 w := by
    rw [wag_gap_upper]
    exact Int.mul_pos (Int.sub_pos_of_lt ha) hk
  have h1 := Int.add_lt_add_right hp (wagNum k0 w)
  rw [Int.zero_add, Int.sub_add_cancel] at h1
  exact h1

theorem wag_a_one (k0 w : Int) : wagDen 1 k0 w = wagNum k0 w := by
  unfold wagDen wagNum
  rw [Int.one_mul]

theorem wag_zero_leak (a k0 : Int) : a * wagNum k0 0 = wagDen a k0 0 := by
  unfold wagNum wagDen
  rw [Int.add_zero, Int.add_zero]

theorem wag_zero_k0 (a w : Int) : wagNum 0 w = wagDen a 0 w := by
  unfold wagNum wagDen
  rw [Int.mul_zero, Int.zero_add]

theorem wag_total_band (a k0 w : Int) :
    (a * wagNum k0 w - wagDen a k0 w) + (wagDen a k0 w - wagNum k0 w) = (a - 1) * (w + k0) := by
  rw [wag_gap_lower, wag_gap_upper, <- Int.mul_add (a - 1) w k0]

theorem wagNum_scale (c k0 w : Int) : wagNum (c * k0) (c * w) = c * wagNum k0 w := by
  unfold wagNum
  exact (Int.mul_add c k0 w).symm

theorem wagDen_scale (c a k0 w : Int) : wagDen a (c * k0) (c * w) = c * wagDen a k0 w := by
  unfold wagDen
  rw [<- Int.mul_assoc a c k0, Int.mul_comm a c, Int.mul_assoc c a k0, <- Int.mul_add c (a * k0) w]

theorem wagNum_pos {k0 w : Int} (hk : 0 < k0) (hw : 0 <= w) : 0 < wagNum k0 w := by
  unfold wagNum
  exact Int.add_pos_of_pos_of_nonneg hk hw

theorem wagDen_pos {a k0 w : Int} (ha1 : 1 <= a) (hk : 0 < k0) (hw : 0 <= w) : 0 < wagDen a k0 w := by
  unfold wagDen
  have ha0 : 0 < a := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ha1
  exact Int.add_pos_of_pos_of_nonneg (Int.mul_pos ha0 hk) hw

theorem kirchDiv2_antisymm (f12 f21 : Int) : kirchDiv2 f21 f12 = -(kirchDiv2 f12 f21) := by
  unfold kirchDiv2
  rw [@Int.neg_sub f12 f21]

theorem kirchDiv2_sum_zero (f12 f21 : Int) : kirchDiv2 f12 f21 + kirchDiv2 f21 f12 = 0 := by
  rw [kirchDiv2_antisymm f12 f21, Int.add_right_neg]

theorem kirchDiv2_diag (f : Int) : kirchDiv2 f f = 0 := by
  unfold kirchDiv2
  exact Int.sub_self f

theorem kirchDiv2_add (a1 b1 a2 b2 : Int) :
    kirchDiv2 (a1 + a2) (b1 + b2) = kirchDiv2 a1 b1 + kirchDiv2 a2 b2 := by
  unfold kirchDiv2
  rw [@Int.sub_eq_add_neg (a1 + a2) (b1 + b2), @Int.neg_add b1 b2]
  rw [Int.add_assoc a1 a2 (-b1 + -b2), Int.add_comm a2 (-b1 + -b2), Int.add_assoc (-b1) (-b2) a2]
  rw [Int.add_comm (-b2) a2, <- Int.add_assoc a1 (-b1) (a2 + -b2)]
  rw [<- @Int.sub_eq_add_neg a1 b1, <- @Int.sub_eq_add_neg a2 b2]

theorem kirch_three_node_conserve (f12 f21 f23 f32 f31 f13 : Int) :
    (kirchDiv2 f12 f21 + kirchDiv2 f13 f31) +
    (kirchDiv2 f21 f12 + kirchDiv2 f23 f32) +
    (kirchDiv2 f31 f13 + kirchDiv2 f32 f23) = 0 := by
  have hp : forall x y z : Int, (x + y) + (-x + z) = y + z := by
    intro x y z
    rw [Int.add_comm x y, Int.add_assoc y x (-x + z), <- Int.add_assoc x (-x) z, Int.add_right_neg, Int.zero_add]
  rw [kirchDiv2_antisymm f12 f21, kirchDiv2_antisymm f13 f31, kirchDiv2_antisymm f23 f32]
  rw [hp (kirchDiv2 f12 f21) (kirchDiv2 f13 f31) (kirchDiv2 f23 f32)]
  rw [Int.add_assoc (kirchDiv2 f13 f31) (kirchDiv2 f23 f32) (-(kirchDiv2 f13 f31) + -(kirchDiv2 f23 f32))]
  rw [Int.add_comm (kirchDiv2 f23 f32) (-(kirchDiv2 f13 f31) + -(kirchDiv2 f23 f32))]
  rw [Int.add_assoc (-(kirchDiv2 f13 f31)) (-(kirchDiv2 f23 f32)) (kirchDiv2 f23 f32), Int.add_left_neg, Int.add_zero]
  exact Int.add_right_neg (kirchDiv2 f13 f31)

theorem pdom_chain {pex pd pi1 pi2 : Int} (hd : 0 <= pd) (hi1 : 0 <= pi1) (hi2 : 0 <= pi2) :
    pex <= pex + pd + (pi1 + pi2) := by
  have h1 : pex <= pex + pd := by
    have t := Int.add_le_add_left hd pex
    rw [Int.add_zero] at t
    exact t
  have h2 : 0 <= pi1 + pi2 := Int.add_nonneg hi1 hi2
  have h3 := Int.add_le_add h1 h2
  rw [Int.add_zero] at h3
  exact h3

end KineticDiscriminationWagCost
