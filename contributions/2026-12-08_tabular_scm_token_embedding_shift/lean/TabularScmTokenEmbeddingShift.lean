/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11190
  Kothapalli, Fey, Leskovec et al. — TLP View-Bias Shift Invariance & Quadratic Margins
  (20 theorems, Init-only).
-/

namespace TabularScmTokenEmbeddingShift

def viewTok (h e : Int) : Int := h + e

def viewDiffSq (h1 h2 e : Int) : Int := (viewTok h1 e - viewTok h2 e) * (viewTok h1 e - viewTok h2 e)

theorem tlp_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem viewTok_diff_cancel (h1 h2 e : Int) : viewTok h1 e - viewTok h2 e = h1 - h2 := by
  unfold viewTok
  exact Int.add_sub_add_right h1 e h2

theorem viewDiffSq_invar_e (h1 h2 e : Int) : viewDiffSq h1 h2 e = (h1 - h2) * (h1 - h2) := by
  unfold viewDiffSq
  rw [viewTok_diff_cancel]

theorem viewDiffSq_nonneg (h1 h2 e : Int) : 0 <= viewDiffSq h1 h2 e := by
  rw [viewDiffSq_invar_e]
  exact tlp_sq_nonneg (h1 - h2)

theorem viewDiffSq_self (h e : Int) : viewDiffSq h h e = 0 := by
  rw [viewDiffSq_invar_e, Int.sub_self, Int.mul_zero]

theorem viewDiffSq_symm (h1 h2 e : Int) : viewDiffSq h1 h2 e = viewDiffSq h2 h1 e := by
  rw [viewDiffSq_invar_e, viewDiffSq_invar_e, <- Int.neg_sub h2 h1, Int.neg_mul_neg]

theorem viewDiffSq_scale (k h1 h2 e : Int) :
    viewDiffSq (k * h1) (k * h2) e = k * k * viewDiffSq h1 h2 e := by
  rw [viewDiffSq_invar_e, viewDiffSq_invar_e, <- Int.mul_sub k h1 h2]
  rw [Int.mul_assoc k (h1 - h2) (k * (h1 - h2)), Int.mul_comm (h1 - h2) (k * (h1 - h2))]
  rw [Int.mul_assoc k (h1 - h2) (h1 - h2), <- Int.mul_assoc k k ((h1 - h2) * (h1 - h2))]

theorem viewDiffSq_shift_h (h1 h2 e c : Int) :
    viewDiffSq (h1 + c) (h2 + c) e = viewDiffSq h1 h2 e := by
  rw [viewDiffSq_invar_e, viewDiffSq_invar_e, Int.add_sub_add_right]

theorem viewDiffSq_neg (h1 h2 e : Int) :
    viewDiffSq (-h1) (-h2) e = viewDiffSq h1 h2 e := by
  rw [viewDiffSq_invar_e, viewDiffSq_invar_e]
  rw [@Int.sub_eq_add_neg (-h1) (-h2), <- @Int.neg_add h1 (-h2), Int.neg_mul_neg, <- @Int.sub_eq_add_neg h1 h2]

theorem viewTok_zero_e (h : Int) : viewTok h 0 = h := Int.add_zero h

theorem viewTok_zero_h (e : Int) : viewTok 0 e = e := Int.zero_add e

theorem viewTok_comm (h e : Int) : viewTok h e = viewTok e h := Int.add_comm h e

theorem viewTok_mono_h {h1 h2 e : Int} (hh : h1 <= h2) : viewTok h1 e <= viewTok h2 e :=
  Int.add_le_add_right hh e

theorem viewTok_mono_e {h e1 e2 : Int} (he : e1 <= e2) : viewTok h e1 <= viewTok h e2 :=
  Int.add_le_add_left he h

theorem viewTok_add_shift (h e c : Int) : viewTok (h + c) e = viewTok h e + c := by
  unfold viewTok
  rw [Int.add_assoc h c e, Int.add_comm c e, <- Int.add_assoc h e c]

theorem viewTok_scale (k h e : Int) : viewTok (k * h) (k * e) = k * viewTok h e := by
  unfold viewTok
  exact (Int.mul_add k h e).symm

theorem viewTok_sample : viewTok 3 7 = 10 := rfl

theorem viewDiffSq_sample : viewDiffSq 5 2 100 = 9 := rfl

theorem viewDiffSq_self_sample : viewDiffSq 4 4 99 = 0 := rfl

theorem viewTok_neg_sample : viewTok (-2) 5 = 3 := by decide

end TabularScmTokenEmbeddingShift
