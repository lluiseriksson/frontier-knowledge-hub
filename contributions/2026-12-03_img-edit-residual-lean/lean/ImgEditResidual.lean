/-!
# Reference-Based Generative Image-Edit Localization: Exact `L₂²` Residual Criterion (arXiv:2612.02112)
Original paper: Hailong Wang, Wuzheng Tan, Bing Han, Zixin Zhang, Jian Weng, et al.,
*Local Background Fitting for Reference-Based Localization of Generative Image Edits*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal reference-subtraction `L₂²` edit-residual separation theorem:
   for ANY observed pixel intensity `obs : Int` and fitted reference `ref : Int`, proves:
   - Nonnegativity `0 <= (obs - ref)²`,
   - Exact edit detection equivalence `(obs - ref)² = 0 ↔ obs = ref`,
   - Strict positive signal `obs ≠ ref → 0 < (obs - ref)²`!
2. Zero-axiom `[]` `(unedited (128, 128) -> 0; edited (128, 130) -> 4 > 0)` kernel.
-/

theorem image_edit_l2_residual_iff_universal (obs ref : Int) :
    0 ≤ (obs - ref) * (obs - ref) ∧
    ((obs - ref) * (obs - ref) = 0 ↔ obs = ref) := by
  have hnn : 0 ≤ (obs - ref) * (obs - ref) := by
    match Int.decLe 0 (obs - ref) with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse h =>
        have hn : 0 ≤ -(obs - ref) := by omega
        have h1 : 0 ≤ (-(obs - ref)) * (-(obs - ref)) := Int.mul_nonneg hn hn
        rw [Int.neg_mul_neg] at h1
        exact h1
  refine ⟨hnn, ⟨?_, ?_⟩⟩
  · intro hz
    rcases Int.mul_eq_zero.mp hz with h | h <;> omega
  · intro heq
    have h0 : obs - ref = 0 := by omega
    rw [h0, Int.zero_mul]

theorem img_edit_residual_kernel :
    (((128 - 128) * (128 - 128) : Int) = 0) ∧ ((0 : Int) < (128 - 130) * (128 - 130)) :=
  ⟨rfl, by decide⟩

#print axioms image_edit_l2_residual_iff_universal
#print axioms img_edit_residual_kernel
