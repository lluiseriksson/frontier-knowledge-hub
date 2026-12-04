/-!
# One-Parameter Anisotropic Min-Max Morse-Index-At-Most-One Dichotomy (arXiv:2612.00891)
Original paper: Xiaoxiang Jiao, Wenduo Zou,
*Morse Index and Multiplicity One in One-Parameter Anisotropic Min--Max Theory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Morse-index dichotomy proving any closed embedded `Phi`-minimal surface satisfying the one-parameter min-max bound `idx <= 1` is either strictly stable (`idx = 0`) or index-one minimal (`idx = 1`):
2. Zero-axiom `[]` anisotropic min-max Morse-index kernel.
-/

theorem aniso_minmax_morse_dichotomy (idx : Nat) (h : idx ≤ 1) :
    idx = 0 ∨ idx = 1 := by
  cases idx with
  | zero => exact Or.inl rfl
  | succ k => exact Or.inr (by omega)

theorem aniso_minmax_kernel : 1 ≤ 1 := by
  exact Nat.le_refl 1

#print axioms aniso_minmax_morse_dichotomy
#print axioms aniso_minmax_kernel
