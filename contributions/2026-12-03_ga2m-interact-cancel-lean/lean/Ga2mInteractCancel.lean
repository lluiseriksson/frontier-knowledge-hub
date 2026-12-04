/-!
# Generalized Additive Model Pairwise Interaction Mixed-Difference Isolation (arXiv:2612.02132)
Original paper: Nico Hambauer, Julian Rosenberger, Maximilian Veitl, Patrick Zschech, Mathias Kraus,
*Beyond Heatmaps: Evaluating More Effective Feature Interaction Visualizations for Generalized Additive Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal GA2M mixed second-difference identity proving intercept `f0` and univariate main effects `g1, g2` cancel identically, isolating pure pairwise interaction `h12(a,c) - h12(a,d) - h12(b,c) + h12(b,d)`:
2. Zero-axiom `[]` GA2M interaction kernel.
-/

theorem ga2m_mixed_diff_isolates_interaction
    (f0 g1a g1b g2c g2d hac had hbc hbd : Int) :
    (f0 + g1a + g2c + hac) - (f0 + g1a + g2d + had) -
    (f0 + g1b + g2c + hbc) + (f0 + g1b + g2d + hbd) =
    hac - had - hbc + hbd := by
  omega

theorem ga2m_kernel :
    ((3 + 3 + (-1) + 2) - (3 + 3 + (-10) + 5) - (3 + 9 + (-1) + 8) + (3 + 9 + (-10) + 20) : Int) =
    2 - 5 - 8 + 20 := by
  decide

#print axioms ga2m_mixed_diff_isolates_interaction
#print axioms ga2m_kernel
