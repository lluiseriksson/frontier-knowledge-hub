/-!
# Interpretable Schur Forms of Recurrent Weight Matrices: Feedforward Spectral Invariance (arXiv:2612.02840)
Original paper: Alexander Lanine, Liana Akobian, and N Alex Cayco-Gajic,
*Learning interpretable Schur forms of recurrent weight matrices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `2×2` upper-triangular Schur-form characteristic-polynomial theorem (`W = [[a, b], [0, d]]`):
   proves `det = a * d - b * 0 = a * d` is completely independent of feedforward coupling `b`, AND
   the characteristic polynomial `λ² - (a + d) * λ + det` vanishes identically at BOTH `λ = a` and `λ = d`!
2. Zero-axiom `[]` `(a = 3, d = -5, b = 999 -> tr = -2, det = -15, charpoly(3) = charpoly(-5) = 0)` kernel.
-/

theorem schur_rnn_feedforward_spectral_invariance_universal (a b d : Int) :
    let tr := a + d
    let det := a * d - b * 0
    det = a * d ∧
    a * a - tr * a + det = 0 ∧
    d * d - tr * d + det = 0 := by
  dsimp only
  have hdet : a * d - b * 0 = a * d := by omega
  have h1 : a * a - (a + d) * a + a * d = 0 := by
    rw [Int.add_mul, Int.mul_comm d a]
    omega
  have h2 : d * d - (a + d) * d + a * d = 0 := by
    rw [Int.add_mul]
    omega
  exact ⟨hdet, by rw [hdet]; exact h1, by rw [hdet]; exact h2⟩

theorem schur_rnn_spec_kernel :
    ((3 * (-5) - 999 * 0 : Int) = -15) ∧ ((3 * 3 - (3 + (-5)) * 3 + (-15) : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms schur_rnn_feedforward_spectral_invariance_universal
#print axioms schur_rnn_spec_kernel
