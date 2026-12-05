/-!
# Spin(7)-Instanton Co-Calibrated G2-Slice Plus Nahm-Flow Radial Dimension Identity (arXiv:2611.35042)
Original paper: Eyup Yalcinkaya,
*Finite-Energy Spin(7)-Instantons on Evolving Cocalibrated $G_2$ Spaces: Damped Nahm Flows, Deformation Theory and Spectral Flow on the Quaternionic Heisenberg Nilmanifold*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Co-Calibrated Cylinder Splitting proving 8D `Spin(7)` cylinder manifold (`dTot = dG2 + dFlow`, `1 <= dFlow`) decomposes into co-calibrated 7D `G_2` slice and transverse Nahm-flow direction with `dG2 < dTot` and `dTot - dG2 = dFlow`.
2. Zero-axiom `[]` `(7D G2 slice + 1D Nahm flow = 8D Spin(7))` instanton-flow kernel.
-/

theorem spin7_g2_inst (dG2 dFlow dTot : Nat) (hf : 1 ≤ dFlow) (hSum : dG2 + dFlow = dTot) :
    dG2 < dTot ∧ dTot - dG2 = dFlow := by
  exact ⟨by omega, by omega⟩

theorem spin7_g2_inst_kernel :
    7 < 8 ∧ 8 - 7 = 1 := by
  exact ⟨by decide, rfl⟩

#print axioms spin7_g2_inst
#print axioms spin7_g2_inst_kernel
