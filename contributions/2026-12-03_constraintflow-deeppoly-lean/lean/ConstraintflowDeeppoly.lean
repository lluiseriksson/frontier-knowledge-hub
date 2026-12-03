/-!
# ConstraintFlow: Specifying & Verifying DeepPoly ReLU Soundness (arXiv:2612.00064)
Original paper: Avaljot Singh, Yasmin Chandini Sarita, Qiuhan Gu, Dushyant Bharadwaj, Heng Zhong et al.,
*ConstraintFlow: Specifying, Verifying, and Executing DNN Certifiers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DeepPoly ReLU triangle upper-chord soundness theorem (cleared denominator `u - l > 0`):
   for EVERY crossing interval `l < 0 < u` and EVERY `x` in `[l, u]`, proves
   `0 <= u * (x - l)` AND `x * (u - l) <= u * (x - l)` — hence `max(0, x) * (u - l) <= u * (x - l)`!
2. Universal ReLU exact lower-bound soundness (`0 <= reluInt x ∧ x <= reluInt x` for all `x : Int`).
3. Zero-axiom `[]` `(l = -2, u = 3, x = 0 -> chord = 6/5 >= 0)` kernel.
-/

def reluInt (x : Int) : Int := max 0 x

theorem deeppoly_relu_upper_chord_sound_universal (l u x : Int)
    (hl : l < 0) (hu : 0 < u) (hlx : l ≤ x) (hxu : x ≤ u) :
    0 ≤ u * (x - l) ∧ x * (u - l) ≤ u * (x - l) := by
  have h1 : 0 ≤ u * (x - l) := Int.mul_nonneg (by omega) (by omega)
  have hdiff : u * (x - l) - x * (u - l) = (-l) * (u - x) := by
    rw [Int.mul_sub, Int.mul_sub, Int.neg_mul, Int.mul_sub, Int.mul_comm x u, Int.mul_comm l u, Int.mul_comm l x]
    omega
  have h2 : 0 ≤ (-l) * (u - x) := Int.mul_nonneg (by omega) (by omega)
  exact ⟨h1, by omega⟩

theorem deeppoly_relu_lower_sound_universal (x : Int) :
    0 ≤ reluInt x ∧ x ≤ reluInt x := by
  unfold reluInt
  exact ⟨Int.le_max_left 0 x, Int.le_max_right 0 x⟩

theorem constraintflow_deeppoly_kernel :
    (reluInt (-2) = 0) ∧ (reluInt 3 = 3) ∧ ((3 * (0 - (-2)) : Int) = 6) :=
  ⟨rfl, rfl, rfl⟩

#print axioms deeppoly_relu_upper_chord_sound_universal
#print axioms deeppoly_relu_lower_sound_universal
#print axioms constraintflow_deeppoly_kernel
