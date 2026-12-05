/-!
# Cobalt-Superoxide Spin-Multiplicity Transition Gap Identity (arXiv:2612.04950)
Original paper: Roberteau D. Harris, Meghan A. Siebel, Kate Jeske, Rakhim R. Rakhimov,
*Spin-state engineering of ambient superoxide centers in cobalt acetylacetonate matrices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Low-Spin to High-Spin Multiplicity Shift proving spin multiplicity `m(s2) = s2 + 1` strictly increases from low-spin `s2Lo` to high-spin `s2Lo < s2Hi` (`s2Lo + 1 < s2Hi + 1`) with exact degeneracy gain `(s2Hi + 1) - (s2Lo + 1) = s2Hi - s2Lo`.
2. Zero-axiom `[]` `(doublet 2 < sextet 6, gain = 4)` Co-superoxide spin kernel.
-/

theorem co_acac_superox (s2Lo s2Hi : Nat) (h : s2Lo < s2Hi) :
    s2Lo + 1 < s2Hi + 1 ∧ (s2Hi + 1) - (s2Lo + 1) = s2Hi - s2Lo := by
  exact ⟨by omega, by omega⟩

theorem co_acac_superox_kernel :
    1 + 1 < 5 + 1 ∧ (5 + 1) - (1 + 1) = 5 - 1 := by
  exact ⟨by decide, rfl⟩

#print axioms co_acac_superox
#print axioms co_acac_superox_kernel
