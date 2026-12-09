/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11086
  Busch & Calandra — Classifier-Free Guidance Affine Combination & Extrapolation Laws
  (20 theorems, Init-only).
-/

namespace DiffusionCfgAffineGuidance

def cfgComb (u s d0 dc : Int) : Int := (u - s) * d0 + s * dc

theorem cfgComb_eq_shift (u s d0 dc : Int) : cfgComb u s d0 dc = u * d0 + s * (dc - d0) := by
  unfold cfgComb
  rw [Int.sub_mul u s d0, Int.mul_sub s dc d0]
  rw [@Int.sub_eq_add_neg (u * d0) (s * d0), @Int.sub_eq_add_neg (s * dc) (s * d0)]
  rw [Int.add_assoc (u * d0) (-(s * d0)) (s * dc), Int.add_comm (-(s * d0)) (s * dc)]

theorem cfgComb_zero (u d0 dc : Int) : cfgComb u 0 d0 dc = u * d0 := by
  unfold cfgComb
  rw [Int.sub_zero, Int.zero_mul, Int.add_zero]

theorem cfgComb_full (u d0 dc : Int) : cfgComb u u d0 dc = u * dc := by
  unfold cfgComb
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem cfgComb_const (u s d : Int) : cfgComb u s d d = u * d := by
  rw [cfgComb_eq_shift, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem cfgComb_diff_s (u s1 s2 d0 dc : Int) :
    cfgComb u s2 d0 dc - cfgComb u s1 d0 dc = (s2 - s1) * (dc - d0) := by
  rw [cfgComb_eq_shift u s2 d0 dc, cfgComb_eq_shift u s1 d0 dc]
  rw [@Int.sub_eq_add_neg (u * d0 + s2 * (dc - d0)) (u * d0 + s1 * (dc - d0)), @Int.neg_add (u * d0) (s1 * (dc - d0))]
  rw [Int.add_comm (u * d0) (s2 * (dc - d0)), Int.add_assoc (s2 * (dc - d0)) (u * d0) (-(u * d0) + -(s1 * (dc - d0)))]
  rw [<- Int.add_assoc (u * d0) (-(u * d0)) (-(s1 * (dc - d0))), Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (s2 * (dc - d0)) (s1 * (dc - d0)), Int.sub_mul s2 s1 (dc - d0)]

theorem cfgComb_ge_d0 {u s d0 dc : Int} (hs : 0 <= s) (hd : d0 <= dc) :
    u * d0 <= cfgComb u s d0 dc := by
  rw [cfgComb_eq_shift]
  have h1 := Int.add_le_add_left (Int.mul_nonneg hs (Int.sub_nonneg_of_le hd)) (u * d0)
  rw [Int.add_zero] at h1
  exact h1

theorem cfgComb_le_dc {u s d0 dc : Int} (hsu : s <= u) (hd : d0 <= dc) :
    cfgComb u s d0 dc <= u * dc := by
  have h : u * dc - cfgComb u s d0 dc = (u - s) * (dc - d0) := by
    rw [<- cfgComb_full u d0 dc, cfgComb_diff_s u s u d0 dc]
  apply Int.le_of_sub_nonneg
  rw [h]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hsu) (Int.sub_nonneg_of_le hd)

theorem cfgComb_extrap_ge_dc {u s d0 dc : Int} (hsu : u <= s) (hd : d0 <= dc) :
    u * dc <= cfgComb u s d0 dc := by
  have h : cfgComb u s d0 dc - u * dc = (s - u) * (dc - d0) := by
    rw [<- cfgComb_full u d0 dc, cfgComb_diff_s u u s d0 dc]
  apply Int.le_of_sub_nonneg
  rw [h]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hsu) (Int.sub_nonneg_of_le hd)

theorem cfgComb_mono_s {u s1 s2 d0 dc : Int} (hs : s1 <= s2) (hd : d0 <= dc) :
    cfgComb u s1 d0 dc <= cfgComb u s2 d0 dc := by
  apply Int.le_of_sub_nonneg
  rw [cfgComb_diff_s]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hs) (Int.sub_nonneg_of_le hd)

theorem cfgComb_anti_s {u s1 s2 d0 dc : Int} (hs : s1 <= s2) (hd : dc <= d0) :
    cfgComb u s2 d0 dc <= cfgComb u s1 d0 dc := by
  apply Int.le_of_sub_nonneg
  rw [cfgComb_diff_s]
  have hneg : dc - d0 <= 0 := by
    have t := Int.sub_le_sub_right hd d0
    rw [Int.sub_self] at t
    exact t
  have hn : 0 <= -(dc - d0) := Int.neg_nonneg_of_nonpos hneg
  have hp : 0 <= (s1 - s2) * (dc - d0) := by
    rw [<- Int.neg_mul_neg (s1 - s2) (dc - d0), @Int.neg_sub s1 s2]
    exact Int.mul_nonneg (Int.sub_nonneg_of_le hs) hn
  exact hp

theorem cfgComb_mono_d0 {u s d1 d2 dc : Int} (hsu : s <= u) (hd : d1 <= d2) :
    cfgComb u s d1 dc <= cfgComb u s d2 dc := by
  unfold cfgComb
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hd (Int.sub_nonneg_of_le hsu)) (s * dc)

theorem cfgComb_mono_dc {u s d0 c1 c2 : Int} (hs : 0 <= s) (hc : c1 <= c2) :
    cfgComb u s d0 c1 <= cfgComb u s d0 c2 := by
  unfold cfgComb
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hc hs) ((u - s) * d0)

theorem cfgComb_scale_val (c u s d0 dc : Int) :
    cfgComb u s (c * d0) (c * dc) = c * cfgComb u s d0 dc := by
  unfold cfgComb
  rw [<- Int.mul_assoc (u - s) c d0, Int.mul_comm (u - s) c, Int.mul_assoc c (u - s) d0]
  rw [<- Int.mul_assoc s c dc, Int.mul_comm s c, Int.mul_assoc c s dc]
  rw [<- Int.mul_add c ((u - s) * d0) (s * dc)]

theorem cfgComb_shift_val (u s d0 dc off : Int) :
    cfgComb u s (d0 + off) (dc + off) = cfgComb u s d0 dc + u * off := by
  rw [cfgComb_eq_shift, cfgComb_eq_shift]
  rw [Int.mul_add u d0 off]
  have h1 : (dc + off) - (d0 + off) = dc - d0 := by
    rw [@Int.sub_eq_add_neg (dc + off) (d0 + off), @Int.neg_add d0 off]
    rw [Int.add_assoc dc off (-d0 + -off), Int.add_comm (-d0) (-off)]
    rw [<- Int.add_assoc off (-off) (-d0), Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg dc d0]
  rw [h1, Int.add_assoc (u * d0) (u * off) (s * (dc - d0)), Int.add_comm (u * off) (s * (dc - d0))]
  rw [<- Int.add_assoc (u * d0) (s * (dc - d0)) (u * off)]

theorem cfgComb_midpoint (d0 dc : Int) : cfgComb 2 1 d0 dc = d0 + dc := by
  unfold cfgComb
  have h1 : (2 : Int) - 1 = 1 := rfl
  rw [h1, Int.one_mul, Int.one_mul]

theorem cfgComb_double_extrap (d0 dc : Int) : cfgComb 1 2 d0 dc = 2 * dc - d0 := by
  unfold cfgComb
  have h1 : (1 : Int) - 2 = -1 := rfl
  rw [h1, Int.neg_mul 1 d0, Int.one_mul, Int.add_comm (-d0) (2 * dc), <- @Int.sub_eq_add_neg (2 * dc) d0]

theorem cfgComb_reflect (u s d0 dc : Int) : cfgComb u (u - s) dc d0 = cfgComb u s d0 dc := by
  unfold cfgComb
  have h1 : u - (u - s) = s := by
    rw [@Int.sub_eq_add_neg u (u - s), @Int.sub_eq_add_neg u s, @Int.neg_add u (-s), Int.neg_neg]
    rw [<- Int.add_assoc u (-u) s, Int.add_right_neg, Int.zero_add]
  rw [h1, Int.add_comm (s * dc) ((u - s) * d0)]

theorem cfgComb_add_inputs (u s a1 b1 a2 b2 : Int) :
    cfgComb u s (a1 + a2) (b1 + b2) = cfgComb u s a1 b1 + cfgComb u s a2 b2 := by
  unfold cfgComb
  rw [Int.mul_add (u - s) a1 a2, Int.mul_add s b1 b2]
  rw [Int.add_assoc ((u - s) * a1) ((u - s) * a2) (s * b1 + s * b2)]
  rw [Int.add_comm ((u - s) * a2) (s * b1 + s * b2)]
  rw [Int.add_assoc (s * b1) (s * b2) ((u - s) * a2), Int.add_comm (s * b2) ((u - s) * a2)]
  rw [<- Int.add_assoc ((u - s) * a1) (s * b1) ((u - s) * a2 + s * b2)]

theorem cfgComb_neg_vals (u s d0 dc : Int) : cfgComb u s (-d0) (-dc) = -(cfgComb u s d0 dc) := by
  unfold cfgComb
  rw [Int.mul_neg (u - s) d0, Int.mul_neg s dc, <- @Int.neg_add ((u - s) * d0) (s * dc)]

theorem cfgComb_bounds_both {u s d0 dc : Int} (hs : 0 <= s) (hsu : s <= u) (hd : d0 <= dc) :
    u * d0 <= cfgComb u s d0 dc /\ cfgComb u s d0 dc <= u * dc :=
  And.intro (cfgComb_ge_d0 hs hd) (cfgComb_le_dc hsu hd)

end DiffusionCfgAffineGuidance
