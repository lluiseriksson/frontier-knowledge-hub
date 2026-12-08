/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11251
  Das, Thakur, Kurmi & Verma — Gated Delta Rule Update Equivalence
  (20 theorems, Init-only).
-/

namespace GatedDeltaRuleAdjoint

def deltaFormA (scale alpha beta s v : Int) : Int :=
  alpha * s * (scale - beta) + scale * (beta * v)

def deltaFormB (scale alpha beta s v : Int) : Int :=
  scale * (alpha * s) + beta * (scale * v - alpha * s)

def errScaled (scale sVal v : Int) : Int := scale * scale * v - sVal

theorem gdr_two_forms_eq (scale alpha beta s v : Int) :
    deltaFormA scale alpha beta s v = deltaFormB scale alpha beta s v := by
  unfold deltaFormA deltaFormB
  rw [Int.mul_sub (alpha * s) scale beta, Int.mul_sub beta (scale * v) (alpha * s)]
  rw [Int.mul_comm (alpha * s) scale, Int.mul_comm beta (alpha * s)]
  rw [Int.mul_comm beta v, <- Int.mul_assoc scale v beta, Int.mul_comm beta (scale * v)]
  rw [@Int.sub_eq_add_neg (scale * (alpha * s)) (alpha * s * beta)]
  rw [@Int.sub_eq_add_neg (scale * v * beta) (alpha * s * beta)]
  rw [Int.add_assoc (scale * (alpha * s)) (-(alpha * s * beta)) (scale * v * beta)]
  rw [Int.add_comm (-(alpha * s * beta)) (scale * v * beta)]

theorem gdr_err_contraction (scale alpha beta s v : Int) :
    errScaled scale (deltaFormB scale alpha beta s v) v =
    (scale - beta) * (scale * v - alpha * s) := by
  unfold errScaled deltaFormB
  rw [Int.sub_mul scale beta (scale * v - alpha * s)]
  rw [Int.mul_sub scale (scale * v) (alpha * s), <- Int.mul_assoc scale scale v]
  rw [@Int.sub_eq_add_neg (scale * scale * v) (scale * (alpha * s) + beta * (scale * v - alpha * s))]
  rw [@Int.neg_add (scale * (alpha * s)) (beta * (scale * v - alpha * s))]
  rw [<- Int.add_assoc (scale * scale * v) (-(scale * (alpha * s))) (-(beta * (scale * v - alpha * s)))]
  rw [<- @Int.sub_eq_add_neg (scale * scale * v) (scale * (alpha * s))]
  rw [<- @Int.sub_eq_add_neg (scale * scale * v - scale * (alpha * s)) (beta * (scale * v - alpha * s))]

theorem gdr_full_step (alpha s v : Int) : deltaFormA 1 alpha 1 s v = v := by
  unfold deltaFormA
  rw [Int.sub_self, Int.mul_zero, Int.zero_add, Int.one_mul, Int.one_mul]

theorem gdr_zero_lr (scale alpha s v : Int) : deltaFormA scale alpha 0 s v = scale * (alpha * s) := by
  unfold deltaFormA
  rw [Int.sub_zero, Int.zero_mul, Int.mul_zero, Int.add_zero, Int.mul_comm (alpha * s) scale]

theorem gdr_zero_decay (scale beta s v : Int) : deltaFormA scale 0 beta s v = scale * (beta * v) := by
  unfold deltaFormA
  rw [Int.zero_mul, Int.zero_mul, Int.zero_add]

theorem gdr_zero_prev (scale alpha beta v : Int) : deltaFormA scale alpha beta 0 v = scale * (beta * v) := by
  unfold deltaFormA
  rw [Int.mul_zero alpha, Int.zero_mul, Int.zero_add]

theorem gdr_fixed_point (alpha s : Int) : deltaFormA 1 alpha 1 s (alpha * s) = alpha * s :=
  gdr_full_step alpha s (alpha * s)

theorem gdr_formA_mono_v {scale alpha beta s v1 v2 : Int} (hs : 0 <= scale) (hb : 0 <= beta) (hv : v1 <= v2) :
    deltaFormA scale alpha beta s v1 <= deltaFormA scale alpha beta s v2 := by
  unfold deltaFormA
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul_of_nonneg_left hv hb) hs) _

theorem gdr_formA_mono_s {scale alpha beta s1 s2 v : Int}
    (ha : 0 <= alpha) (hb : beta <= scale) (hs : s1 <= s2) :
    deltaFormA scale alpha beta s1 v <= deltaFormA scale alpha beta s2 v := by
  unfold deltaFormA
  exact Int.add_le_add_right
    (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hs ha) (Int.sub_nonneg_of_le hb))
    _

theorem gdr_formB_stationary (scale alpha beta s : Int) :
    deltaFormB scale alpha beta s 0 = (scale - beta) * (alpha * s) := by
  unfold deltaFormB
  rw [Int.mul_zero scale, Int.zero_sub, Int.mul_neg, Int.sub_mul scale beta (alpha * s)]
  rw [@Int.sub_eq_add_neg (scale * (alpha * s)) (beta * (alpha * s))]

theorem gdr_err_after_full (scale alpha s v : Int) :
    errScaled scale (deltaFormB scale alpha scale s v) v = 0 := by
  rw [gdr_err_contraction, Int.sub_self, Int.zero_mul]

theorem gdr_err_nonneg_pos {scale alpha beta s v : Int}
    (hb : beta <= scale) (herr : alpha * s <= scale * v) :
    0 <= errScaled scale (deltaFormB scale alpha beta s v) v := by
  rw [gdr_err_contraction]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hb) (Int.sub_nonneg_of_le herr)

theorem gdr_err_zero_lr (scale alpha s v : Int) :
    errScaled scale (deltaFormB scale alpha 0 s v) v = scale * (scale * v - alpha * s) := by
  rw [gdr_err_contraction, Int.sub_zero]

theorem gdr_linear_s (scale alpha beta s1 s2 : Int) :
    deltaFormA scale alpha beta (s1 + s2) 0 = deltaFormA scale alpha beta s1 0 + deltaFormA scale alpha beta s2 0 := by
  unfold deltaFormA
  rw [Int.mul_zero beta, Int.mul_zero scale, Int.add_zero, Int.add_zero, Int.add_zero]
  rw [Int.mul_add alpha s1 s2, Int.add_mul (alpha * s1) (alpha * s2) (scale - beta)]

theorem gdr_neg_state (scale alpha beta s : Int) :
    deltaFormA scale alpha beta (-s) 0 = -(deltaFormA scale alpha beta s 0) := by
  unfold deltaFormA
  rw [Int.mul_zero beta, Int.mul_zero scale, Int.add_zero, Int.add_zero, Int.mul_neg alpha s, Int.neg_mul (alpha * s) (scale - beta)]

theorem gdr_unit_preserve (s : Int) : deltaFormA 1 1 0 s 0 = s := by
  rw [gdr_zero_lr, Int.one_mul, Int.one_mul]

theorem gdr_blend_mid (s v : Int) : deltaFormA 2 1 1 s v = 1 * s * 1 + 2 * (1 * v) := rfl

theorem gdr_sample_formA : deltaFormA 10 9 3 5 4 = 435 := rfl

theorem gdr_sample_formB : deltaFormB 10 9 3 5 4 = 435 := rfl

theorem gdr_sample_err : errScaled 10 (deltaFormB 10 9 3 5 4) 4 = -35 := rfl

end GatedDeltaRuleAdjoint
