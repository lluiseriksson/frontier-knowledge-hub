/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11013
  Voros — NXDirection Residual Stream ReLU Ablation Contraction
  (20 theorems, Init-only).
-/

namespace NxStreamReluAblation

def hingeDot (x : Int) : Int := if _h : 0 <= x then x else 0

def dot2 (h1 h2 d1 d2 : Int) : Int := h1 * d1 + h2 * d2

def normSq2 (d1 d2 : Int) : Int := d1 * d1 + d2 * d2

def ablateStep (h alpha gate d : Int) : Int := h - alpha * gate * d

def postProj (hd alpha dSq : Int) : Int := hd - alpha * hingeDot hd * dSq

theorem nx_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem hingeDot_nonneg (x : Int) : 0 <= hingeDot x := by
  unfold hingeDot
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl 0

theorem hingeDot_eq_self {x : Int} (h : 0 <= x) : hingeDot x = x := by
  unfold hingeDot
  exact dite_eq_left h

theorem hingeDot_eq_zero {x : Int} (h : x <= 0) : hingeDot x = 0 := by
  unfold hingeDot
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h0 =>
    have heq : x = 0 := Int.le_antisymm h h0
    rw [dite_eq_left h0, heq]
  | isFalse h0 => exact dite_eq_right h0

theorem normSq2_nonneg (d1 d2 : Int) : 0 <= normSq2 d1 d2 :=
  Int.add_nonneg (nx_sq_nonneg d1) (nx_sq_nonneg d2)

theorem dot2_ablate_id (h1 h2 d1 d2 alpha gate : Int) :
    dot2 (ablateStep h1 alpha gate d1) (ablateStep h2 alpha gate d2) d1 d2 =
      dot2 h1 h2 d1 d2 - alpha * gate * normSq2 d1 d2 := by
  unfold dot2 ablateStep normSq2
  rw [Int.sub_mul h1 (alpha * gate * d1) d1, Int.sub_mul h2 (alpha * gate * d2) d2]
  rw [Int.mul_assoc (alpha * gate) d1 d1, Int.mul_assoc (alpha * gate) d2 d2]
  rw [Int.mul_add (alpha * gate) (d1 * d1) (d2 * d2)]
  rw [@Int.sub_eq_add_neg (h1 * d1) (alpha * gate * (d1 * d1))]
  rw [@Int.sub_eq_add_neg (h2 * d2) (alpha * gate * (d2 * d2))]
  rw [@Int.sub_eq_add_neg (h1 * d1 + h2 * d2) (alpha * gate * (d1 * d1) + alpha * gate * (d2 * d2))]
  rw [@Int.neg_add (alpha * gate * (d1 * d1)) (alpha * gate * (d2 * d2))]
  rw [Int.add_assoc (h1 * d1) (-(alpha * gate * (d1 * d1))) (h2 * d2 + -(alpha * gate * (d2 * d2)))]
  rw [Int.add_comm (-(alpha * gate * (d1 * d1))) (h2 * d2 + -(alpha * gate * (d2 * d2)))]
  rw [Int.add_assoc (h2 * d2) (-(alpha * gate * (d2 * d2))) (-(alpha * gate * (d1 * d1)))]
  rw [Int.add_comm (-(alpha * gate * (d2 * d2))) (-(alpha * gate * (d1 * d1)))]
  rw [<- Int.add_assoc (h1 * d1) (h2 * d2) (-(alpha * gate * (d1 * d1)) + -(alpha * gate * (d2 * d2)))]

theorem postProj_unit_erasure {hd : Int} (hh : 0 <= hd) : postProj hd 1 1 = 0 := by
  unfold postProj
  rw [hingeDot_eq_self hh, Int.one_mul, Int.mul_one, Int.sub_self]

theorem postProj_safe_preserve {hd alpha dSq : Int} (hh : hd <= 0) :
    postProj hd alpha dSq = hd := by
  unfold postProj
  rw [hingeDot_eq_zero hh, Int.mul_zero, Int.zero_mul, Int.sub_zero]

theorem postProj_le_hd {hd alpha dSq : Int} (ha : 0 <= alpha) (hdSq : 0 <= dSq) :
    postProj hd alpha dSq <= hd := by
  unfold postProj
  exact Int.sub_le_self hd (Int.mul_nonneg (Int.mul_nonneg ha (hingeDot_nonneg hd)) hdSq)

theorem postProj_zero_alpha (hd dSq : Int) : postProj hd 0 dSq = hd := by
  unfold postProj
  rw [Int.zero_mul, Int.zero_mul, Int.sub_zero]

theorem postProj_nonneg_le_one {hd alpha : Int} (hh : 0 <= hd) (ha1 : alpha <= 1) :
    0 <= postProj hd alpha 1 := by
  unfold postProj
  rw [hingeDot_eq_self hh, Int.mul_one]
  apply Int.sub_nonneg_of_le
  have hm := Int.mul_le_mul_of_nonneg_right ha1 hh
  rw [Int.one_mul] at hm
  exact hm

theorem postProj_anti_alpha {hd a1 a2 dSq : Int} (hdSq : 0 <= dSq) (ha : a1 <= a2) :
    postProj hd a2 dSq <= postProj hd a1 dSq := by
  unfold postProj
  have hm := Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right ha (hingeDot_nonneg hd)) hdSq
  exact Int.sub_le_sub_left hm hd

theorem ablateStep_zero_alpha (h gate d : Int) : ablateStep h 0 gate d = h := by
  unfold ablateStep
  rw [Int.zero_mul, Int.zero_mul, Int.sub_zero]

theorem ablateStep_zero_gate (h alpha d : Int) : ablateStep h alpha 0 d = h := by
  unfold ablateStep
  rw [Int.mul_zero, Int.zero_mul, Int.sub_zero]

theorem ablateStep_zero_d (h alpha gate : Int) : ablateStep h alpha gate 0 = h := by
  unfold ablateStep
  rw [Int.mul_zero, Int.sub_zero]

theorem ablateStep_ortho_normSq (h1 h2 d1 d2 : Int) :
    normSq2 d1 d2 * normSq2 (normSq2 d1 d2 * h1 - dot2 h1 h2 d1 d2 * d1)
      (normSq2 d1 d2 * h2 - dot2 h1 h2 d1 d2 * d2) >= 0 :=
  Int.mul_nonneg (normSq2_nonneg d1 d2) (normSq2_nonneg _ _)

theorem dot2_ortho_exact (h1 h2 d1 d2 : Int) :
    dot2 (normSq2 d1 d2 * h1 - dot2 h1 h2 d1 d2 * d1)
         (normSq2 d1 d2 * h2 - dot2 h1 h2 d1 d2 * d2) d1 d2 = 0 := by
  unfold dot2 normSq2
  rw [Int.sub_mul ((d1 * d1 + d2 * d2) * h1) ((h1 * d1 + h2 * d2) * d1) d1]
  rw [Int.sub_mul ((d1 * d1 + d2 * d2) * h2) ((h1 * d1 + h2 * d2) * d2) d2]
  rw [Int.mul_assoc (d1 * d1 + d2 * d2) h1 d1, Int.mul_assoc (d1 * d1 + d2 * d2) h2 d2]
  rw [Int.mul_assoc (h1 * d1 + h2 * d2) d1 d1, Int.mul_assoc (h1 * d1 + h2 * d2) d2 d2]
  have h4 : forall a b c d : Int, (a - b) + (c - d) = (a + c) - (b + d) := by
    intro a b c d
    rw [@Int.sub_eq_add_neg a b, @Int.sub_eq_add_neg c d, @Int.sub_eq_add_neg (a + c) (b + d)]
    rw [@Int.neg_add b d, Int.add_assoc a (-b) (c + -d), Int.add_comm (-b) (c + -d)]
    rw [Int.add_assoc c (-d) (-b), Int.add_comm (-d) (-b), <- Int.add_assoc a c (-b + -d)]
  rw [h4 ((d1 * d1 + d2 * d2) * (h1 * d1)) ((h1 * d1 + h2 * d2) * (d1 * d1))
         ((d1 * d1 + d2 * d2) * (h2 * d2)) ((h1 * d1 + h2 * d2) * (d2 * d2))]
  rw [<- Int.mul_add (d1 * d1 + d2 * d2) (h1 * d1) (h2 * d2)]
  rw [<- Int.mul_add (h1 * d1 + h2 * d2) (d1 * d1) (d2 * d2)]
  rw [Int.mul_comm (d1 * d1 + d2 * d2) (h1 * d1 + h2 * d2), Int.sub_self]

theorem dot2_comm_h_d (h1 h2 d1 d2 : Int) : dot2 d1 d2 h1 h2 = dot2 h1 h2 d1 d2 := by
  unfold dot2
  rw [Int.mul_comm d1 h1, Int.mul_comm d2 h2]

theorem dot2_scale (c h1 h2 d1 d2 : Int) : dot2 (c * h1) (c * h2) d1 d2 = c * dot2 h1 h2 d1 d2 := by
  unfold dot2
  rw [Int.mul_assoc c h1 d1, Int.mul_assoc c h2 d2, <- Int.mul_add c (h1 * d1) (h2 * d2)]

theorem normSq2_zero_iff (d1 d2 : Int) : normSq2 d1 d2 = normSq2 d2 d1 := by
  unfold normSq2
  exact Int.add_comm (d1 * d1) (d2 * d2)

end NxStreamReluAblation
