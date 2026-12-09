/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11123
  Wang et al. — GeoWeave Preconditioner Spectral Bounds 1/20 < M(h) <= 1 & Gap Laws
  (20 theorems, Init-only).
-/

namespace GeoweaveOperatorBounds

def precNum (h : Int) : Int := h + 20

def precDen (h : Int) : Int := 20 * (h + 1)

def precTopGap (h : Int) : Int := precDen h - precNum h

theorem precNum_identity (h : Int) : (h + 1) + 19 = precNum h := by
  unfold precNum
  rw [Int.add_assoc h 1 19]
  rfl

theorem precNum_pos {h : Int} (hh : 0 <= h) : 0 < precNum h := by
  unfold precNum
  exact Int.add_pos_of_nonneg_of_pos hh (by decide : (0 : Int) < 20)

theorem precDen_pos {h : Int} (hh : 0 <= h) : 0 < precDen h := by
  unfold precDen
  exact Int.mul_pos (by decide : (0 : Int) < 20) (Int.add_pos_of_nonneg_of_pos hh (by decide : (0 : Int) < 1))

theorem precTopGap_factored (h : Int) : precTopGap h = 19 * h := by
  unfold precTopGap precDen precNum
  rw [Int.mul_add 20 h 1, Int.mul_one 20]
  rw [@Int.sub_eq_add_neg (20 * h + 20) (h + 20), @Int.neg_add h 20]
  rw [Int.add_assoc (20 * h) 20 (-h + -20), Int.add_comm (-h) (-20)]
  rw [<- Int.add_assoc 20 (-20) (-h), Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (20 * h) h]
  have h19 : 20 * h - h = 19 * h := by
    have ht : (20 : Int) = 19 + 1 := rfl
    rw [ht, Int.add_mul 19 1 h, Int.one_mul h, Int.add_sub_cancel]
  exact h19

theorem precTopGap_nonneg {h : Int} (hh : 0 <= h) : 0 <= precTopGap h := by
  rw [precTopGap_factored]
  exact Int.mul_nonneg (by decide : (0 : Int) <= 19) hh

theorem precNum_le_den {h : Int} (hh : 0 <= h) : precNum h <= precDen h :=
  Int.le_of_sub_nonneg (precTopGap_nonneg hh)

theorem precNum_eq_den_at_zero : precNum 0 = precDen 0 := rfl

theorem precNum_gt_one_den {h : Int} (_hh : 0 <= h) : h + 1 < precNum h := by
  unfold precNum
  have h19 : (1 : Int) < 20 := by decide
  exact Int.add_lt_add_left h19 h

theorem precDen_gt_floor (h : Int) : 20 * (h + 1) = precDen h := rfl

theorem precNum_step (h : Int) : precNum (h + 1) = precNum h + 1 := by
  unfold precNum
  rw [Int.add_assoc h 1 20, Int.add_comm 1 20, <- Int.add_assoc h 20 1]

theorem precDen_step (h : Int) : precDen (h + 1) = precDen h + 20 := by
  unfold precDen
  rw [Int.mul_add 20 (h + 1) 1, Int.mul_one 20]

theorem precNum_mono {h1 h2 : Int} (hh : h1 <= h2) : precNum h1 <= precNum h2 := by
  unfold precNum
  exact Int.add_le_add_right hh 20

theorem precDen_mono {h1 h2 : Int} (hh : h1 <= h2) : precDen h1 <= precDen h2 := by
  unfold precDen
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_right hh 1) (by decide : (0 : Int) <= 20)

theorem precCross_anti {h1 h2 : Int} (hh : h1 <= h2) :
    precNum h2 * precDen h1 <= precNum h1 * precDen h2 := by
  unfold precNum precDen
  rw [<- Int.mul_assoc (h2 + 20) 20 (h1 + 1), Int.mul_comm (h2 + 20) 20, Int.mul_assoc 20 (h2 + 20) (h1 + 1)]
  rw [<- Int.mul_assoc (h1 + 20) 20 (h2 + 1), Int.mul_comm (h1 + 20) 20, Int.mul_assoc 20 (h1 + 20) (h2 + 1)]
  apply Int.mul_le_mul_of_nonneg_left _ (by decide : (0 : Int) <= 20)
  rw [Int.add_mul h2 20 (h1 + 1), Int.mul_add h2 h1 1, Int.mul_one h2, Int.mul_add 20 h1 1, Int.mul_one 20]
  rw [Int.add_mul h1 20 (h2 + 1), Int.mul_add h1 h2 1, Int.mul_one h1, Int.mul_add 20 h2 1, Int.mul_one 20, Int.mul_comm h1 h2]
  have hgrp2 : forall a b : Int, (a * b + b) + (20 * a + 20) = a * b + (b + 20 * a) + 20 := by
    intro a b
    rw [Int.add_assoc (a * b) b (20 * a + 20), <- Int.add_assoc b (20 * a) 20, <- Int.add_assoc (a * b) (b + 20 * a) 20]
  have hL0 : h2 * h1 + h2 + (20 * h1 + 20) = h2 * h1 + (h2 + 20 * h1) + 20 := by
    rw [Int.add_assoc (h2 * h1) h2 (20 * h1 + 20), <- Int.add_assoc h2 (20 * h1) 20, <- Int.add_assoc (h2 * h1) (h2 + 20 * h1) 20]
  rw [hgrp2 h2 h1, hL0]
  apply Int.add_le_add_right _ 20
  apply Int.add_le_add_left _ (h2 * h1)
  have h19 : 19 * h1 <= 19 * h2 := Int.mul_le_mul_of_nonneg_left hh (by decide : (0 : Int) <= 19)
  have hsum := Int.add_le_add_left h19 (h1 + h2)
  have h20 : forall x : Int, x + 19 * x = 20 * x := by
    intro x
    have ht : (20 : Int) = 1 + 19 := rfl
    rw [ht, Int.add_mul 1 19 x, Int.one_mul x]
  have hL : (h1 + h2) + 19 * h1 = h2 + 20 * h1 := by
    rw [Int.add_comm h1 h2, Int.add_assoc h2 h1 (19 * h1), h20 h1]
  have hR : (h1 + h2) + 19 * h2 = h1 + 20 * h2 := by
    rw [Int.add_assoc h1 h2 (19 * h2), h20 h2]
  rw [<- hL, <- hR]
  exact hsum

theorem precTopGap_mono {h1 h2 : Int} (hh : h1 <= h2) : precTopGap h1 <= precTopGap h2 := by
  rw [precTopGap_factored, precTopGap_factored]
  exact Int.mul_le_mul_of_nonneg_left hh (by decide : (0 : Int) <= 19)

theorem precTopGap_scale (k h : Int) : precTopGap (k * h) = k * precTopGap h := by
  rw [precTopGap_factored, precTopGap_factored, <- Int.mul_assoc 19 k h, Int.mul_comm 19 k, Int.mul_assoc k 19 h]

theorem precNum_sample : precNum 19 = 39 := rfl

theorem precDen_sample : precDen 19 = 400 := rfl

theorem precTopGap_sample : precTopGap 19 = 361 := rfl

theorem precTopGap_zero_sample : precTopGap 0 = 0 := rfl

end GeoweaveOperatorBounds
