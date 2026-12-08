/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11157
  Liu et al. — FuseBack Convex Gated Blend Sandwich & Complementarity Bounds
  (20 theorems, Init-only).
-/

namespace FusebackConvexGateBlend

def gateBlend (s a f g : Int) : Int := a * f + (s - a) * g

theorem gateBlend_zero (s f g : Int) : gateBlend s 0 f g = s * g := by
  unfold gateBlend
  rw [Int.zero_mul f, Int.sub_zero, Int.zero_add]

theorem gateBlend_full (s f g : Int) : gateBlend s s f g = s * f := by
  unfold gateBlend
  rw [Int.sub_self, Int.zero_mul g, Int.add_zero]

theorem gateBlend_diag (s a f : Int) : gateBlend s a f f = s * f := by
  unfold gateBlend
  rw [<- Int.add_mul a (s - a) f, Int.add_comm a (s - a), Int.sub_add_cancel]

theorem gateBlend_dual_symm (s a f g : Int) : gateBlend s (s - a) f g = gateBlend s a g f := by
  unfold gateBlend
  have hs : s - (s - a) = a := by
    rw [@Int.sub_eq_add_neg s (s - a), @Int.neg_sub s a, @Int.sub_eq_add_neg a s]
    rw [Int.add_comm a (-s), <- Int.add_assoc s (-s) a, Int.add_right_neg, Int.zero_add]
  rw [hs, Int.add_comm ((s - a) * f) (a * g)]

theorem gateBlend_complement_sum (s a f g : Int) :
    gateBlend s a f g + gateBlend s a g f = s * (f + g) := by
  unfold gateBlend
  rw [Int.mul_add s f g]
  rw [Int.add_assoc (a * f) ((s - a) * g) (a * g + (s - a) * f)]
  rw [<- Int.add_assoc ((s - a) * g) (a * g) ((s - a) * f)]
  rw [<- Int.add_mul (s - a) a g, Int.sub_add_cancel]
  rw [Int.add_comm (s * g) ((s - a) * f), <- Int.add_assoc (a * f) ((s - a) * f) (s * g)]
  rw [<- Int.add_mul a (s - a) f, Int.add_comm a (s - a), Int.sub_add_cancel]

theorem gateBlend_gap_g (s a f g : Int) : gateBlend s a f g - s * g = a * (f - g) := by
  unfold gateBlend
  have hg : s * g = a * g + (s - a) * g := by
    rw [<- Int.add_mul a (s - a) g, Int.add_comm a (s - a), Int.sub_add_cancel]
  rw [hg]
  rw [@Int.sub_eq_add_neg (a * f + (s - a) * g) (a * g + (s - a) * g), @Int.neg_add (a * g) ((s - a) * g)]
  rw [Int.add_assoc (a * f) ((s - a) * g) (-(a * g) + -((s - a) * g))]
  rw [Int.add_comm (-(a * g)) (-((s - a) * g)), <- Int.add_assoc ((s - a) * g) (-((s - a) * g)) (-(a * g))]
  rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg (a * f) (a * g), <- Int.mul_sub a f g]

theorem gateBlend_ge_min {s a f g : Int} (ha : 0 <= a) (hfg : g <= f) :
    s * g <= gateBlend s a f g := by
  have hg := gateBlend_gap_g s a f g
  have hnn : 0 <= a * (f - g) := Int.mul_nonneg ha (Int.sub_nonneg_of_le hfg)
  rw [<- hg] at hnn
  exact Int.le_of_sub_nonneg hnn

theorem gateBlend_le_max {s a f g : Int} (has : a <= s) (hfg : g <= f) :
    gateBlend s a f g <= s * f := by
  have h1 : s * f - gateBlend s a f g = (s - a) * (f - g) := by
    have hf : s * f = gateBlend s a f f := (gateBlend_diag s a f).symm
    rw [hf]
    unfold gateBlend
    rw [@Int.sub_eq_add_neg (a * f + (s - a) * f) (a * f + (s - a) * g), @Int.neg_add (a * f) ((s - a) * g)]
    rw [Int.add_comm (-(a * f)) (-((s - a) * g))]
    rw [Int.add_assoc (a * f) ((s - a) * f) (-((s - a) * g) + -(a * f))]
    rw [<- Int.add_assoc ((s - a) * f) (-((s - a) * g)) (-(a * f))]
    rw [Int.add_comm ((s - a) * f + -((s - a) * g)) (-(a * f))]
    rw [<- Int.add_assoc (a * f) (-(a * f)) ((s - a) * f + -((s - a) * g)), Int.add_right_neg, Int.zero_add]
    rw [<- @Int.sub_eq_add_neg ((s - a) * f) ((s - a) * g), <- Int.mul_sub (s - a) f g]
  have hnn : 0 <= (s - a) * (f - g) := Int.mul_nonneg (Int.sub_nonneg_of_le has) (Int.sub_nonneg_of_le hfg)
  rw [<- h1] at hnn
  exact Int.le_of_sub_nonneg hnn

theorem gateBlend_nonneg {s a f g : Int} (ha : 0 <= a) (has : a <= s) (hf : 0 <= f) (hg : 0 <= g) :
    0 <= gateBlend s a f g := by
  unfold gateBlend
  exact Int.add_nonneg (Int.mul_nonneg ha hf) (Int.mul_nonneg (Int.sub_nonneg_of_le has) hg)

theorem gateBlend_mono_a {s a1 a2 f g : Int} (ha : a1 <= a2) (hfg : g <= f) :
    gateBlend s a1 f g <= gateBlend s a2 f g := by
  have h1 := Int.mul_le_mul_of_nonneg_right ha (Int.sub_nonneg_of_le hfg)
  rw [<- gateBlend_gap_g s a1 f g, <- gateBlend_gap_g s a2 f g] at h1
  exact Int.le_of_sub_le_sub_right h1

theorem gateBlend_mono_f {s a f1 f2 g : Int} (ha : 0 <= a) (hf : f1 <= f2) :
    gateBlend s a f1 g <= gateBlend s a f2 g := by
  unfold gateBlend
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hf ha) ((s - a) * g)

theorem gateBlend_mono_g {s a f g1 g2 : Int} (has : a <= s) (hg : g1 <= g2) :
    gateBlend s a f g1 <= gateBlend s a f g2 := by
  unfold gateBlend
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hg (Int.sub_nonneg_of_le has)) (a * f)

theorem gateBlend_shift (s a f g c : Int) :
    gateBlend s a (f + c) (g + c) = gateBlend s a f g + s * c := by
  unfold gateBlend
  rw [Int.mul_add a f c, Int.mul_add (s - a) g c]
  rw [Int.add_assoc (a * f) (a * c) ((s - a) * g + (s - a) * c)]
  rw [Int.add_comm (a * c) ((s - a) * g + (s - a) * c), Int.add_assoc ((s - a) * g) ((s - a) * c) (a * c)]
  rw [<- Int.add_assoc (a * f) ((s - a) * g) ((s - a) * c + a * c)]
  rw [<- Int.add_mul (s - a) a c, Int.sub_add_cancel]

theorem gateBlend_scale_fg (k s a f g : Int) :
    gateBlend s a (k * f) (k * g) = k * gateBlend s a f g := by
  unfold gateBlend
  rw [<- Int.mul_assoc a k f, Int.mul_comm a k, Int.mul_assoc k a f]
  rw [<- Int.mul_assoc (s - a) k g, Int.mul_comm (s - a) k, Int.mul_assoc k (s - a) g]
  rw [<- Int.mul_add k (a * f) ((s - a) * g)]

theorem gateBlend_scale_gate (k s a f g : Int) :
    gateBlend (k * s) (k * a) f g = k * gateBlend s a f g := by
  unfold gateBlend
  rw [<- Int.mul_sub k s a, Int.mul_assoc k a f, Int.mul_assoc k (s - a) g]
  rw [<- Int.mul_add k (a * f) ((s - a) * g)]

theorem gateBlend_half (_a f g : Int) : gateBlend 2 1 f g = f + g := by
  unfold gateBlend
  have h21 : (2 : Int) - 1 = 1 := rfl
  rw [h21, Int.one_mul, Int.one_mul]

theorem gateBlend_sample : gateBlend 4 1 8 4 = 20 := rfl

theorem gateBlend_zero_sample : gateBlend 5 0 3 7 = 35 := rfl

theorem gateBlend_full_sample : gateBlend 5 5 3 7 = 15 := rfl

theorem gateBlend_mid_sample : gateBlend 2 1 6 10 = 16 := rfl

end FusebackConvexGateBlend
