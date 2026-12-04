/-!
# GHZ2 (z = 12.34) Starburst-Dominated Majority Luminosity Partition (arXiv:2612.00237)
Original paper: Ikki Mitsuhashi, Jorge A. Zavala, Javier Alvarez-Marquez, Yuichi Harikane, Tom J.L.C. Bakx, Marco Castellano,
*Ultra Deep MIRI/MRS observations of GHZ2 at $z=12.34$: Insights into its starburst-dominated nature with limited AGN contribution*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal starburst-majority criterion proving `lAGN < lSB` in total bolometric emission `lTot = lSB + lAGN` forces AGN fraction strictly below half (`2 * lAGN < lTot`) and starburst fraction strictly above half (`lTot < 2 * lSB`):
2. Zero-axiom `[]` `(860, 140, 1000)` GHZ2 kernel.
-/

theorem ghz2_starburst_majority (lSB lAGN lTot : Nat) (hsum : lSB + lAGN = lTot) (hdom : lAGN < lSB) :
    2 * lAGN < lTot ∧ lTot < 2 * lSB := by
  exact ⟨by omega, by omega⟩

theorem ghz2_kernel : 2 * 140 < 860 + 140 ∧ 860 + 140 < 2 * 860 := by
  exact ⟨by decide, by decide⟩

#print axioms ghz2_starburst_majority
#print axioms ghz2_kernel
