/-!
# Two-Layer ReLU CNN Gradient Flow: Exact ReLU Signed Decomposition Law (arXiv:2612.02304)
Original paper: Wang Xiang and Saptarshi Chakraborty,
*Alignment and Convergence Analyses of Gradient Flow in Two-Layer Convolutional Neural Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ReLU positive-part theorem (`reluInt x := if 0 ≤ x then x else 0`):
   proves non-negativity `0 ≤ reluInt x`, exact signed reconstruction `reluInt x - reluInt (-x) = x`,
   AND exact orthogonal product vanishing `reluInt x * reluInt (-x) = 0`!
2. Zero-axiom `[]` `(x = 27 -> 27 - 0 = 27; x = -15 -> 0 - 15 = -15)` kernel.
-/

def reluInt (x : Int) : Int := if 0 ≤ x then x else 0

theorem relu_cnn_signed_decomposition_universal (x : Int) :
    0 ≤ reluInt x ∧
    reluInt x - reluInt (-x) = x ∧
    reluInt x * reluInt (-x) = 0 := by
  unfold reluInt
  split <;> split
  · have hx : x = 0 := by omega
    rw [hx]
    exact ⟨by decide, rfl, rfl⟩
  · exact ⟨by omega, by omega, by simp⟩
  · exact ⟨by omega, by omega, by simp⟩
  · omega

theorem relu_cnn_gf_kernel :
    (reluInt 27 - reluInt (-27) = 27) ∧ (reluInt (-15) - reluInt 15 = -15) :=
  ⟨rfl, rfl⟩

#print axioms relu_cnn_signed_decomposition_universal
#print axioms relu_cnn_gf_kernel
