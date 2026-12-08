/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11236
  Liu, Liu, Fan & Hua — AHEAD Gated Global-Local Convex Interpolation
  (20 theorems, Init-only).
-/

namespace AheadGatedDualPathwayBlend

def gateBlend (scale g eGlob eLoc : Int) : Int :=
  g * eGlob + (scale - g) * eLoc

theorem gateBlend_swap (scale g eGlob eLoc : Int) :
    gateBlend scale g eGlob eLoc = gateBlend scale (scale - g) eLoc eGlob := by
  unfold gateBlend
  rw [@Int.sub_eq_add_neg scale (scale - g), @Int.neg_sub scale g]
  rw [Int.add_comm scale (g - scale), @Int.sub_eq_add_neg g scale]
  rw [Int.add_assoc g (-scale) scale, Int.add_left_neg, Int.add_zero]
  rw [Int.add_comm (g * eGlob) ((scale - g) * eLoc)]

theorem gateBlend_equal (scale g x : Int) : gateBlend scale g x x = scale * x := by
  unfold gateBlend
  rw [<- Int.add_mul g (scale - g) x, Int.add_comm g (scale - g), Int.sub_add_cancel]

theorem gateBlend_zero_gate (scale eGlob eLoc : Int) :
    gateBlend scale 0 eGlob eLoc = scale * eLoc := by
  unfold gateBlend
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero]

theorem gateBlend_full_gate (scale eGlob eLoc : Int) :
    gateBlend scale scale eGlob eLoc = scale * eGlob := by
  unfold gateBlend
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem gateBlend_diff_loc (scale g eGlob eLoc : Int) :
    gateBlend scale g eGlob eLoc - scale * eLoc = g * (eGlob - eLoc) := by
  unfold gateBlend
  rw [Int.sub_mul scale g eLoc, Int.mul_sub g eGlob eLoc]
  rw [Int.add_comm (g * eGlob) (scale * eLoc - g * eLoc)]
  rw [@Int.sub_eq_add_neg (scale * eLoc) (g * eLoc), Int.add_assoc (scale * eLoc) (-(g * eLoc)) (g * eGlob)]
  rw [@Int.sub_eq_add_neg (scale * eLoc + (-(g * eLoc) + g * eGlob)) (scale * eLoc)]
  rw [Int.add_comm (scale * eLoc) (-(g * eLoc) + g * eGlob)]
  rw [Int.add_assoc (-(g * eLoc) + g * eGlob) (scale * eLoc) (-(scale * eLoc))]
  rw [Int.add_right_neg, Int.add_zero, Int.add_comm (-(g * eLoc)) (g * eGlob)]
  rw [<- @Int.sub_eq_add_neg (g * eGlob) (g * eLoc)]

theorem gateBlend_ge_loc {scale g eGlob eLoc : Int} (hg : 0 <= g) (he : eLoc <= eGlob) :
    scale * eLoc <= gateBlend scale g eGlob eLoc := by
  have hd : 0 <= gateBlend scale g eGlob eLoc - scale * eLoc := by
    rw [gateBlend_diff_loc]
    exact Int.mul_nonneg hg (Int.sub_nonneg_of_le he)
  exact Int.le_of_sub_nonneg hd

theorem gateBlend_le_glob {scale g eGlob eLoc : Int} (hg : g <= scale) (he : eLoc <= eGlob) :
    gateBlend scale g eGlob eLoc <= scale * eGlob := by
  have hdiff : scale * eGlob - gateBlend scale g eGlob eLoc = (scale - g) * (eGlob - eLoc) := by
    unfold gateBlend
    rw [Int.mul_sub (scale - g) eGlob eLoc, Int.sub_mul scale g eGlob]
    rw [@Int.sub_eq_add_neg (scale * eGlob) (g * eGlob + (scale - g) * eLoc)]
    rw [@Int.neg_add (g * eGlob) ((scale - g) * eLoc)]
    rw [<- Int.add_assoc (scale * eGlob) (-(g * eGlob)) (-((scale - g) * eLoc))]
    rw [<- @Int.sub_eq_add_neg (scale * eGlob) (g * eGlob)]
    rw [<- @Int.sub_eq_add_neg (scale * eGlob - g * eGlob) ((scale - g) * eLoc)]
  have hp : 0 <= scale * eGlob - gateBlend scale g eGlob eLoc := by
    rw [hdiff]
    exact Int.mul_nonneg (Int.sub_nonneg_of_le hg) (Int.sub_nonneg_of_le he)
  exact Int.le_of_sub_nonneg hp

theorem gateBlend_mono_glob {scale g a b eLoc : Int} (hg : 0 <= g) (hab : a <= b) :
    gateBlend scale g a eLoc <= gateBlend scale g b eLoc := by
  unfold gateBlend
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hab hg) ((scale - g) * eLoc)

theorem gateBlend_mono_loc {scale g eGlob a b : Int} (hg : g <= scale) (hab : a <= b) :
    gateBlend scale g eGlob a <= gateBlend scale g eGlob b := by
  unfold gateBlend
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hab (Int.sub_nonneg_of_le hg)) (g * eGlob)

theorem gateBlend_mono_gate {scale g1 g2 eGlob eLoc : Int} (hg : g1 <= g2) (he : eLoc <= eGlob) :
    gateBlend scale g1 eGlob eLoc <= gateBlend scale g2 eGlob eLoc := by
  have hd1 : gateBlend scale g1 eGlob eLoc = scale * eLoc + g1 * (eGlob - eLoc) := by
    rw [<- gateBlend_diff_loc scale g1 eGlob eLoc, Int.add_comm, Int.sub_add_cancel]
  have hd2 : gateBlend scale g2 eGlob eLoc = scale * eLoc + g2 * (eGlob - eLoc) := by
    rw [<- gateBlend_diff_loc scale g2 eGlob eLoc, Int.add_comm, Int.sub_add_cancel]
  rw [hd1, hd2]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hg (Int.sub_nonneg_of_le he)) (scale * eLoc)

theorem gateBlend_midpoint (x y : Int) : gateBlend 2 1 x y = x + y := by
  unfold gateBlend
  rw [show (2 : Int) - 1 = 1 from rfl, Int.one_mul, Int.one_mul]

theorem gateBlend_neg (scale g eGlob eLoc : Int) :
    gateBlend scale g (-eGlob) (-eLoc) = -(gateBlend scale g eGlob eLoc) := by
  unfold gateBlend
  rw [Int.mul_neg, Int.mul_neg, <- @Int.neg_add (g * eGlob) ((scale - g) * eLoc)]

theorem gateBlend_shift (scale g eGlob eLoc c : Int) :
    gateBlend scale g (eGlob + c) (eLoc + c) = gateBlend scale g eGlob eLoc + scale * c := by
  unfold gateBlend
  rw [Int.mul_add g eGlob c, Int.mul_add (scale - g) eLoc c]
  rw [Int.add_assoc (g * eGlob) (g * c) ((scale - g) * eLoc + (scale - g) * c)]
  rw [Int.add_comm (g * c) ((scale - g) * eLoc + (scale - g) * c)]
  rw [Int.add_assoc ((scale - g) * eLoc) ((scale - g) * c) (g * c)]
  rw [<- Int.add_assoc (g * eGlob) ((scale - g) * eLoc) ((scale - g) * c + g * c)]
  rw [<- Int.add_mul (scale - g) g c, Int.sub_add_cancel]

theorem gateBlend_nonneg {scale g eGlob eLoc : Int}
    (hg0 : 0 <= g) (hg1 : g <= scale) (ha : 0 <= eGlob) (hb : 0 <= eLoc) :
    0 <= gateBlend scale g eGlob eLoc :=
  Int.add_nonneg (Int.mul_nonneg hg0 ha) (Int.mul_nonneg (Int.sub_nonneg_of_le hg1) hb)

theorem gateBlend_sample_mid : gateBlend 2 1 10 20 = 30 := rfl

theorem gateBlend_sample_0 : gateBlend 5 0 10 20 = 100 := rfl

theorem gateBlend_sample_1 : gateBlend 5 5 10 20 = 50 := rfl

theorem gateBlend_zero_inputs (scale g : Int) : gateBlend scale g 0 0 = 0 := by
  unfold gateBlend
  rw [Int.mul_zero g, Int.mul_zero (scale - g), Int.add_zero]

theorem gateBlend_anti_gate {scale g1 g2 eGlob eLoc : Int} (hg : g1 <= g2) (he : eGlob <= eLoc) :
    gateBlend scale g2 eGlob eLoc <= gateBlend scale g1 eGlob eLoc := by
  rw [gateBlend_swap scale g1 eGlob eLoc, gateBlend_swap scale g2 eGlob eLoc]
  exact gateBlend_mono_gate (Int.sub_le_sub_left hg scale) he

theorem gateBlend_sample_35 : gateBlend 5 3 10 0 = 30 := rfl

end AheadGatedDualPathwayBlend
