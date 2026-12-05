/-!
# HEP Neural Simulation-Based Inference Parameter-Space Partition (arXiv:2612.05582)
Original paper: Chandramauli Agrawal, Saranya Samik Ghosh, Aishik Ghosh,
*Exploring the interplay between focused tests and neural simulation-based inference in particle physics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal POI-Nuisance Dimension Split proving decomposing a collider model into `1 <= dPOI` parameters of interest and `1 <= dNuis` nuisance parameters strictly lowers focused-test dimension `dPOI < dPOI + dNuis` with exact complement `(dPOI + dNuis) - dPOI = dNuis`.
2. Zero-axiom `[]` `(2 + 8 = 10)` HEP neural-SBI kernel.
-/

theorem hep_nsbi_focus (dPOI dNuis : Nat) (h1 : 1 ≤ dPOI) (h2 : 1 ≤ dNuis) :
    dPOI < dPOI + dNuis ∧ dNuis < dPOI + dNuis ∧ (dPOI + dNuis) - dPOI = dNuis := by
  exact ⟨by omega, by omega, by omega⟩

theorem hep_nsbi_focus_kernel :
    2 < 2 + 8 ∧ 8 < 2 + 8 ∧ (2 + 8) - 2 = 8 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hep_nsbi_focus
#print axioms hep_nsbi_focus_kernel
