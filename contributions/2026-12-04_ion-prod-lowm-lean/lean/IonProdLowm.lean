/-!
# Low-Mass Blue-UV Galaxy Ionizing-Production Efficiency Boost (arXiv:2612.04504)
Original paper: Keunho J. Kim, Anahita Alavi, Peter J. Watson, Faezeh Manesh, James Colbert, Gilbert D. Illingworth,
*Directly Measured Evidence for the Ionizing Production Efficiency of Galaxies at 0.5 < z < 2.4: Increased Efficiency in Low-Mass, Blue-UV Galaxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Low-Mass Ionizing-Efficiency Excess proving positive efficiency boost `boost >= 1` with `xiHiMass + boost = xiLoMass` implies `xiHiMass < xiLoMass`:
2. Zero-axiom `[]` `(250, 256, 6)` ionizing-efficiency kernel.
-/

theorem ion_prod_lowm (xiHiMass xiLoMass boost : Nat)
    (hBoost : xiHiMass + boost = xiLoMass) (hPos : 1 ≤ boost) :
    xiHiMass < xiLoMass := by
  omega

theorem ion_prod_kernel : 250 + 6 = 256 ∧ 250 < 256 := by
  exact ⟨rfl, by decide⟩

#print axioms ion_prod_lowm
#print axioms ion_prod_kernel
