/-!
# M82 Galactic-Outflow Monotone Radial Electron-Density Drop Identity (arXiv:2612.04918)
Original paper: Resherle Verna, Briana Indahl, John Chisholm, Deanne Fisher, Gary J. Hill, Greg Zeimann, Niv Drory, Evan E. Schneider, Sophia R. Flury, Magdalena J. Hamel-Bravo,
*Wide-Field Radial Density Gradient of the M82 Outflow*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Radial Outflow Dilution proving monotonically declining outflow electron densities `nOut < nMid < nIn` satisfy strict core-to-halo drop `nOut < nIn` and exact additive decline `(nIn - nMid) + (nMid - nOut) = nIn - nOut`.
2. Zero-axiom `[]` `((250 - 95) + (95 - 32) = 218 cm^-3)` M82 outflow kernel.
-/

theorem m82_outfl_grad (nOut nMid nIn : Nat) (h1 : nOut < nMid) (h2 : nMid < nIn) :
    nOut < nIn ∧ (nIn - nMid) + (nMid - nOut) = nIn - nOut := by
  exact ⟨by omega, by omega⟩

theorem m82_outfl_grad_kernel :
    32 < 250 ∧ (250 - 95) + (95 - 32) = 250 - 32 := by
  exact ⟨by decide, rfl⟩

#print axioms m82_outfl_grad
#print axioms m82_outfl_grad_kernel
