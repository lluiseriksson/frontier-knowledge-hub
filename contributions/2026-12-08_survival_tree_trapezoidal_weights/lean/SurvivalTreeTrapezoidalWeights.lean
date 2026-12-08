/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11676
  Chumpitaz-Flores & Miranda — Multi-Horizon Survival Decision Tree Weights
  (20 theorems, Init-only).
-/

namespace SurvivalTreeTrapezoidalWeights

def trapNum3 (t1 t2 t3 : Int) : Int := (t2 - t1) + (t3 - t1) + (t3 - t2)

def totalSpan2 (t1 tK : Int) : Int := 2 * (tK - t1)

def leafBrierGap (w r : Int) : Int := w * r - r * r

theorem trapNum3_telescope (t1 t2 t3 : Int) :
    trapNum3 t1 t2 t3 = totalSpan2 t1 t3 := by
  unfold trapNum3 totalSpan2
  have hL : (t2 - t1) + (t3 - t1) = (t2 + t3) - (t1 + t1) := by
    rw [@Int.sub_eq_add_neg t2 t1, @Int.sub_eq_add_neg t3 t1, @Int.sub_eq_add_neg (t2 + t3) (t1 + t1)]
    rw [Int.add_assoc t2 (-t1) (t3 + -t1), Int.add_comm (-t1) (t3 + -t1), Int.add_assoc t3 (-t1) (-t1)]
    rw [<- Int.add_assoc t2 t3 (-t1 + -t1), <- @Int.neg_add t1 t1]
  rw [hL, @Int.sub_eq_add_neg (t2 + t3) (t1 + t1), @Int.sub_eq_add_neg t3 t2]
  rw [Int.add_assoc (t2 + t3) (-(t1 + t1)) (t3 + -t2), Int.add_comm (-(t1 + t1)) (t3 + -t2)]
  rw [<- Int.add_assoc (t2 + t3) (t3 + -t2) (-(t1 + t1))]
  rw [Int.add_comm t3 (-t2), Int.add_assoc t2 t3 (-t2 + t3), <- Int.add_assoc t3 (-t2) t3, Int.add_comm t3 (-t2)]
  rw [Int.add_assoc (-t2) t3 t3, <- Int.add_assoc t2 (-t2) (t3 + t3), Int.add_right_neg, Int.zero_add]
  rw [<- Int.two_mul t3, <- Int.two_mul t1, <- @Int.sub_eq_add_neg (2 * t3) (2 * t1), <- Int.mul_sub 2 t3 t1]

theorem trapNum3_pos {t1 t2 t3 : Int} (h12 : t1 < t2) (h23 : t2 < t3) :
    0 < trapNum3 t1 t2 t3 := by
  unfold trapNum3
  have ha : 0 < t2 - t1 := Int.sub_pos_of_lt h12
  have hb : 0 < t3 - t1 := Int.sub_pos_of_lt (Int.lt_trans h12 h23)
  have hc : 0 < t3 - t2 := Int.sub_pos_of_lt h23
  exact Int.add_pos (Int.add_pos ha hb) hc

theorem totalSpan2_pos {t1 tK : Int} (h : t1 < tK) : 0 < totalSpan2 t1 tK :=
  Int.mul_pos (by decide) (Int.sub_pos_of_lt h)

theorem totalSpan2_nonneg {t1 tK : Int} (h : t1 <= tK) : 0 <= totalSpan2 t1 tK :=
  Int.mul_nonneg (by decide) (Int.sub_nonneg_of_le h)

theorem grid_order_trans {t1 t2 t3 : Int} (h1 : t1 < t2) (h2 : t2 < t3) : t1 < t3 :=
  Int.lt_trans h1 h2

theorem mid_weight_pos {tm1 tp1 : Int} (h : tm1 < tp1) : 0 < tp1 - tm1 :=
  Int.sub_pos_of_lt h

theorem leafBrierGap_nonneg {w r : Int} (hr : 0 <= r) (hw : r <= w) :
    0 <= leafBrierGap w r := by
  unfold leafBrierGap
  have hm : r * r <= w * r := Int.mul_le_mul_of_nonneg_right hw hr
  exact Int.sub_nonneg_of_le hm

theorem leafBrierGap_zero_r (w : Int) : leafBrierGap w 0 = 0 := by
  unfold leafBrierGap
  rw [Int.mul_zero]
  rfl

theorem leafBrierGap_full_r (w : Int) : leafBrierGap w w = 0 :=
  Int.sub_self (w * w)

theorem leafBrierGap_factor (w r : Int) :
    leafBrierGap w r = (w - r) * r := by
  unfold leafBrierGap
  exact (Int.sub_mul w r r).symm

theorem leafBrierGap_symm (w r : Int) :
    leafBrierGap w (w - r) = leafBrierGap w r := by
  rw [leafBrierGap_factor, leafBrierGap_factor]
  have hid : w - (w - r) = r := by
    rw [@Int.sub_eq_add_neg w (w - r), @Int.sub_eq_add_neg w r, Int.neg_add, Int.neg_neg]
    rw [<- Int.add_assoc w (-w) r, Int.add_right_neg, Int.zero_add]
  rw [hid, Int.mul_comm r (w - r)]

theorem leafBrierGap_mono_w {w1 w2 r : Int} (hr : 0 <= r) (hw : w1 <= w2) :
    leafBrierGap w1 r <= leafBrierGap w2 r := by
  unfold leafBrierGap
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right hw hr) (r * r)

theorem min_leaf_size_floor (n : Nat) : 10 <= if 10 <= n then n else 10 := by
  split
  · next h => exact h
  · exact Nat.le_refl 10

theorem min_leaf_size_ge_n {n : Nat} (hn : 10 <= n) :
    (if 10 <= n then n else 10) = n := by
  split
  · rfl
  · next h => exact absurd hn h

theorem min_leaf_size_small {n : Nat} (hn : n <= 10) :
    (if 10 <= n then n else 10) = 10 := by
  split
  · next h => exact Nat.le_antisymm hn h
  · rfl

theorem brier_term_sq_nonneg (z s : Int) : 0 <= (z - s) * (z - s) := by
  cases (inferInstance : Decidable (0 <= z - s)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -(z - s) := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-(z - s)) * (-(z - s)) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem trapNum3_sample : trapNum3 1 3 10 = 18 := rfl

theorem totalSpan2_sample : totalSpan2 1 10 = 18 := rfl

theorem leafBrierGap_sample : leafBrierGap 10 4 = 24 := rfl

theorem leafBrierGap_half : leafBrierGap 10 5 = 25 := rfl

end SurvivalTreeTrapezoidalWeights
