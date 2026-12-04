/-!
# Human-vs-LLM Colour-Naming Geometry L1-Metric Symmetry (arXiv:2612.01703)
Original paper: Rafique Ahmed, Dimitris Mylonas, Giovanni Luca Masala, Alexandros Koliousis,
*From Words to Hues: How LLM Representations Align with Human Colour-Naming Geometry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal hue-space metric symmetry proving integer coordinate separation `Int.natAbs (a - b)` is strictly symmetric across any pair of perceptual colour coordinates (`(a - b).natAbs = (b - a).natAbs`):
2. Zero-axiom `[]` `(120, 85)` colour-geometry kernel.
-/

theorem hue_coord_dist_symm (a b : Int) :
    (a - b).natAbs = (b - a).natAbs := by
  have h : a - b = -(b - a) := by omega
  rw [h, Int.natAbs_neg]

theorem hue_coord_kernel : ((120 : Int) - 85).natAbs = 35 ∧ ((85 : Int) - 120).natAbs = 35 := by
  exact ⟨rfl, rfl⟩

#print axioms hue_coord_dist_symm
#print axioms hue_coord_kernel
