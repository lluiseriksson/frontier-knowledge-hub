/-!
# Prompt-Induced Residual-Trajectory Telescoping Identity (arXiv:2612.01493)
Original paper: Francesco Corielli,
*Prompt-Induced Residual Trajectories: A Schema-Free Framework for Latent Dimension Discovery with Large Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal residual-stream telescoping identity proving three successive layer updates `d1, d2, d3` applied to initial latent coordinate `h0` satisfy exact net displacement `(((h0 + d1) + d2) + d3) - h0 = d1 + d2 + d3`:
2. Zero-axiom `[]` `(10, 4, -2, 7)` PIRT kernel.
-/

theorem pirt_residual_telescope (h0 d1 d2 d3 : Int) :
    (((h0 + d1) + d2) + d3) - h0 = d1 + d2 + d3 := by
  omega

theorem pirt_kernel : ((((10 : Int) + 4) + (-2)) + 7) - 10 = 9 ∧ (4 : Int) + (-2) + 7 = 9 := by
  exact ⟨rfl, rfl⟩

#print axioms pirt_residual_telescope
#print axioms pirt_kernel
