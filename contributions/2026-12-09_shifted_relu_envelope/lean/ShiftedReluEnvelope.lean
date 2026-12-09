/-
  arXiv:2612.10707 — Activation Functions & Normalization in Deep Continual Learning
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ShiftedReluEnvelope

def reluZ (x : Int) : Int := max 0 x
def reluX (x : Int) : Int := max 0 (x + 1)
def reluY (x : Int) : Int := max 0 x - 1
def reluXY (x : Int) : Int := max (-1) x

private theorem max_add_right (a b c : Int) : max a b + c = max (a + c) (b + c) := by
  rcases Int.le_total a b with hab | hba
  · have h2 : a + c <= b + c := Int.add_le_add_right hab c
    rw [Int.max_eq_right hab, Int.max_eq_right h2]
  · have h2 : b + c <= a + c := Int.add_le_add_right hba c
    rw [Int.max_eq_left hba, Int.max_eq_left h2]

theorem relu_nonneg (x : Int) : 0 <= reluZ x := Int.le_max_left 0 x

theorem relu_ge_id (x : Int) : x <= reluZ x := Int.le_max_right 0 x

theorem relu_x_nonneg (x : Int) : 0 <= reluX x := Int.le_max_left 0 (x + 1)

theorem relu_y_ge_neg_one (x : Int) : -1 <= reluY x := by
  unfold reluY
  have hm := Int.add_le_add_right (Int.le_max_left (0 : Int) x) (-1)
  rw [Int.zero_add] at hm
  exact hm

theorem relu_xy_ge_neg_one (x : Int) : -1 <= reluXY x := Int.le_max_left (-1) x

theorem relu_xy_eq_relu_x_sub_one (x : Int) : reluXY x = reluX x - 1 := by
  unfold reluXY reluX
  have hs : max 0 (x + 1) - 1 = max 0 (x + 1) + -1 := Int.sub_eq_add_neg
  rw [hs, max_add_right, Int.zero_add, Int.add_assoc x 1 (-1), Int.add_right_neg, Int.add_zero]

theorem relu_xy_eq_relu_y_succ (x : Int) : reluXY x = reluY (x + 1) := by
  unfold reluXY reluY
  have hs : max 0 (x + 1) - 1 = max 0 (x + 1) + -1 := Int.sub_eq_add_neg
  rw [hs, max_add_right, Int.zero_add, Int.add_assoc x 1 (-1), Int.add_right_neg, Int.add_zero]

theorem relu_x_sub_xy_one (x : Int) : reluX x - reluXY x = 1 := by
  rw [relu_xy_eq_relu_x_sub_one]
  have h1 : reluX x - (reluX x - 1) = reluX x + -(reluX x + -1) := by
    have ha : reluX x - 1 = reluX x + -1 := Int.sub_eq_add_neg
    have hb : reluX x - (reluX x - 1) = reluX x + -(reluX x - 1) := Int.sub_eq_add_neg
    rw [hb, ha]
  rw [h1, Int.neg_add, Int.neg_neg, ← Int.add_assoc (reluX x) (-(reluX x)) 1, Int.add_right_neg, Int.zero_add]

theorem relu_z_sub_y_one (x : Int) : reluZ x - reluY x = 1 := by
  unfold reluZ reluY
  have h1 : max 0 x - (max 0 x - 1) = max 0 x + -(max 0 x + -1) := by
    have ha : max 0 x - 1 = max 0 x + -1 := Int.sub_eq_add_neg
    have hb : max 0 x - (max 0 x - 1) = max 0 x + -(max 0 x - 1) := Int.sub_eq_add_neg
    rw [hb, ha]
  rw [h1, Int.neg_add, Int.neg_neg, ← Int.add_assoc (max 0 x) (-(max 0 x)) 1, Int.add_right_neg, Int.zero_add]

theorem relu_y_le_z (x : Int) : reluY x <= reluZ x := by
  unfold reluY reluZ
  have hs : max 0 x - 1 = max 0 x + -1 := Int.sub_eq_add_neg
  rw [hs]
  have h1 := Int.add_le_add_left (by decide : (-1 : Int) <= 0) (max 0 x)
  rw [Int.add_zero] at h1
  exact h1

theorem relu_z_le_x (x : Int) : reluZ x <= reluX x := by
  unfold reluZ reluX
  exact Int.max_le.mpr ⟨Int.le_max_left 0 (x + 1), Int.le_trans (Int.le_add_of_nonneg_right (by decide : (0 : Int) <= 1)) (Int.le_max_right 0 (x + 1))⟩

theorem relu_y_le_xy (x : Int) : reluY x <= reluXY x := by
  rw [relu_xy_eq_relu_x_sub_one]
  have h1 : max 0 x - 1 <= reluX x - 1 := by
    have hzx : max 0 x <= reluX x := relu_z_le_x x
    have ha : max 0 x - 1 = max 0 x + -1 := Int.sub_eq_add_neg
    have hb : reluX x - 1 = reluX x + -1 := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_right hzx (-1)
  exact h1

theorem relu_xy_le_x (x : Int) : reluXY x <= reluX x := by
  rw [relu_xy_eq_relu_x_sub_one]
  have hs : reluX x - 1 = reluX x + -1 := Int.sub_eq_add_neg
  rw [hs]
  have h1 := Int.add_le_add_left (by decide : (-1 : Int) <= 0) (reluX x)
  rw [Int.add_zero] at h1
  exact h1

theorem relu_monotone {x y : Int} (h : x <= y) : reluZ x <= reluZ y := by
  unfold reluZ
  exact Int.max_le.mpr ⟨Int.le_max_left 0 y, Int.le_trans h (Int.le_max_right 0 y)⟩

theorem relu_x_monotone {x y : Int} (h : x <= y) : reluX x <= reluX y := by
  unfold reluX
  exact Int.max_le.mpr ⟨Int.le_max_left 0 (y + 1), Int.le_trans (Int.add_le_add_right h 1) (Int.le_max_right 0 (y + 1))⟩

theorem relu_xy_monotone {x y : Int} (h : x <= y) : reluXY x <= reluXY y := by
  unfold reluXY
  exact Int.max_le.mpr ⟨Int.le_max_left (-1) y, Int.le_trans h (Int.le_max_right (-1) y)⟩

theorem relu_zero_val : reluZ 0 = 0 := rfl

theorem relu_x_neg_one_val : reluX (-1) = 0 := rfl

theorem relu_xy_zero_val : reluXY 0 = 0 := rfl

theorem shift_envelope_monotone {a b x y : Int} (h : x <= y) :
    reluZ (x + a) + b <= reluZ (y + a) + b :=
  Int.add_le_add_right (relu_monotone (Int.add_le_add_right h a)) b

end ShiftedReluEnvelope
