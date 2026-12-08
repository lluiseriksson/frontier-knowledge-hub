/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11601
  Boos et al. — The Decodability Assessment Benchmark
  (20 theorems, Init-only).
-/

namespace DecodabilityAdjustedBalancedAccuracy

def baTwice (r s : Int) : Int := r + s

def adjBaScaled (r s scale : Int) : Int := 100 * (r + s - scale)

theorem baTwice_symm (r s : Int) : baTwice r s = baTwice s r :=
  Int.add_comm r s

theorem baTwice_nonneg {r s : Int} (hr : 0 <= r) (hs : 0 <= s) :
    0 <= baTwice r s :=
  Int.add_nonneg hr hs

theorem baTwice_le_two_scale {r s scale : Int} (hr : r <= scale) (hs : s <= scale) :
    baTwice r s <= 2 * scale := by
  unfold baTwice
  rw [Int.two_mul]
  exact Int.add_le_add hr hs

theorem adjBaScaled_eq_ba_form (r s scale : Int) :
    adjBaScaled r s scale = 100 * (baTwice r s - scale) := rfl

theorem adjBaScaled_chance (r s : Int) :
    adjBaScaled r s (r + s) = 0 := by
  unfold adjBaScaled
  rw [Int.sub_self, Int.mul_zero]

theorem adjBaScaled_perfect (scale : Int) :
    adjBaScaled scale scale scale = 100 * scale := by
  unfold adjBaScaled
  rw [Int.add_sub_cancel]

theorem adjBaScaled_worst (scale : Int) :
    adjBaScaled 0 0 scale = -(100 * scale) := by
  unfold adjBaScaled
  rw [Int.zero_add, Int.zero_sub, Int.mul_neg]

theorem adjBaScaled_lower {r s scale : Int} (hr : 0 <= r) (hs : 0 <= s) :
    -(100 * scale) <= adjBaScaled r s scale := by
  unfold adjBaScaled
  have h0 : 0 <= r + s := Int.add_nonneg hr hs
  have h1 : -scale <= r + s - scale := by
    rw [@Int.sub_eq_add_neg (r + s) scale]
    have h := Int.add_le_add_right h0 (-scale)
    rw [Int.zero_add] at h
    exact h
  have h2 := Int.mul_le_mul_of_nonneg_left h1 (by decide : (0 : Int) <= 100)
  rw [Int.mul_neg] at h2
  exact h2

theorem adjBaScaled_upper {r s scale : Int} (hr : r <= scale) (hs : s <= scale) :
    adjBaScaled r s scale <= 100 * scale := by
  unfold adjBaScaled
  have h1 : r + s - scale <= scale := by
    have hs2 : r + s <= scale + scale := Int.add_le_add hr hs
    have h := Int.sub_le_sub_right hs2 scale
    rw [Int.add_sub_cancel] at h
    exact h
  exact Int.mul_le_mul_of_nonneg_left h1 (by decide : (0 : Int) <= 100)

theorem adjBaScaled_symm (r s scale : Int) :
    adjBaScaled r s scale = adjBaScaled s r scale := by
  unfold adjBaScaled
  rw [Int.add_comm r s]

theorem adjBaScaled_mono_r {r1 r2 s scale : Int} (hr : r1 <= r2) :
    adjBaScaled r1 s scale <= adjBaScaled r2 s scale := by
  unfold adjBaScaled
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right (Int.add_le_add_right hr s) scale) (by decide)

theorem adjBaScaled_mono_s {r s1 s2 scale : Int} (hs : s1 <= s2) :
    adjBaScaled r s1 scale <= adjBaScaled r s2 scale := by
  unfold adjBaScaled
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right (Int.add_le_add_left hs r) scale) (by decide)

theorem adjBaScaled_zero_all : adjBaScaled 0 0 0 = 0 := rfl

theorem adjBaScaled_swap_flip (r s scale : Int) :
    adjBaScaled (scale - r) (scale - s) scale = -(adjBaScaled r s scale) := by
  unfold adjBaScaled
  rw [<- Int.mul_neg]
  have hid : scale - r + (scale - s) - scale = -(r + s - scale) := by
    rw [@Int.sub_eq_add_neg scale r, @Int.sub_eq_add_neg scale s]
    rw [Int.add_assoc scale (-r) (scale + -s), Int.add_comm (-r) (scale + -s)]
    rw [Int.add_assoc scale (-s) (-r), <- Int.add_assoc scale scale (-s + -r)]
    rw [@Int.sub_eq_add_neg (scale + scale + (-s + -r)) scale]
    rw [Int.add_assoc (scale + scale) (-s + -r) (-scale)]
    rw [Int.add_comm (-s + -r) (-scale), <- Int.add_assoc (scale + scale) (-scale) (-s + -r)]
    rw [Int.add_assoc scale scale (-scale), Int.add_right_neg, Int.add_zero]
    rw [@Int.sub_eq_add_neg (r + s) scale, Int.neg_add, Int.neg_neg, Int.neg_add]
    rw [Int.add_comm (-r) (-s)]
    rw [Int.add_comm (-s + -r) scale]
  rw [hid]

theorem adjBaScaled_half_r (scale : Int) :
    adjBaScaled scale 0 scale = 0 := by
  unfold adjBaScaled
  rw [Int.add_zero, Int.sub_self, Int.mul_zero]

theorem adjBaScaled_half_s (scale : Int) :
    adjBaScaled 0 scale scale = 0 := by
  unfold adjBaScaled
  rw [Int.zero_add, Int.sub_self, Int.mul_zero]

theorem baTwice_diag (p : Int) : baTwice p p = 2 * p :=
  (Int.two_mul p).symm

theorem adjBaScaled_diag_formula (p scale : Int) :
    adjBaScaled p p scale = 100 * (2 * p - scale) := by
  unfold adjBaScaled
  rw [<- Int.two_mul p]

theorem adjBaScaled_sample_chance : adjBaScaled 60 40 100 = 0 := rfl

theorem adjBaScaled_sample_good : adjBaScaled 80 70 100 = 5000 := rfl

end DecodabilityAdjustedBalancedAccuracy
