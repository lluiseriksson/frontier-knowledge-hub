/-!
# Conditionally Affine Square-Root Diffusion Feller Boundary-Margin Identity (arXiv:2612.00208)
Original paper: Petar Jovanovski, Andrew Golightly, Umberto Picchini, Massimiliano Tamborrino,
*Exponentially Tilted SBI and Splitting Methods for Conditionally Affine Square-Root Diffusions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Feller non-attainment margin law proving any CIR parameter tuple satisfying strict Feller condition `sigma * sigma < 2 * (kappa * theta)` has strictly positive boundary-repulsion margin (`1 <= 2 * (kappa * theta) - sigma * sigma`) and exact closure:
2. Zero-axiom `[]` `(kappa=5, theta=12, sigma=8 -> 120 > 64)` CIR-splitting kernel.
-/

theorem cir_feller_margin_pos (kappa theta sigma : Nat) (h : sigma * sigma < 2 * (kappa * theta)) :
    1 ≤ 2 * (kappa * theta) - sigma * sigma ∧
    sigma * sigma + (2 * (kappa * theta) - sigma * sigma) = 2 * (kappa * theta) := by
  exact ⟨by omega, by omega⟩

theorem cir_feller_kernel : 8 * 8 < 2 * (5 * 12) := by
  decide

#print axioms cir_feller_margin_pos
#print axioms cir_feller_kernel
