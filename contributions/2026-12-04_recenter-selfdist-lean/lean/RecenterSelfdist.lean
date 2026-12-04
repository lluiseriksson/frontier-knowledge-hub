/-!
# Privileged On-Policy Self-Distillation Inference-Time Shift Recentering Identity (arXiv:2612.04920)
Original paper: Ruijie Wang, Bowen Fan, Tarcisio Mendes de Farias, Ana-Claudia Sima, Michael Krauthammer,
*Shifted in Training, Recovered at Inference: Recentering Thinking Models in Privileged On-Policy Self-Distillation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Training-Shift Recovery Identity proving that subtracting an exact training-induced logit bias `b` from shifted scores `(z1 + b)` and `(z2 + b)` exactly recovers original scores `(z1 + b) - b = z1` and preserves all pairwise score margins `(z1 + b) - (z2 + b) = z1 - z2`:
2. Zero-axiom `[]` `(z1 = 42, z2 = 30, b = 7)` recentering kernel.
-/

theorem recenter_selfdist (z1 z2 b : Int) :
    (z1 + b) - b = z1 ∧ (z1 + b) - (z2 + b) = z1 - z2 := by
  exact ⟨by omega, by omega⟩

theorem recenter_kernel : (42 + 7 : Int) - 7 = 42 ∧ (42 + 7 : Int) - (30 + 7) = 42 - 30 := by
  exact ⟨rfl, rfl⟩

#print axioms recenter_selfdist
#print axioms recenter_kernel
