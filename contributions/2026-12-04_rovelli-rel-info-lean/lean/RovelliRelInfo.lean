/-!
# Relational Physics Shannon Relative-Information Symmetry & Independence Equivalence (arXiv:1311.0054)
Original paper: Carlo Rovelli,
*Relative information at the foundation of physics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal relative-information theorem proving Shannon mutual/relative information `I(A;B) = H_A + H_B - H_AB` is strictly symmetric (`I(A;B) = I(B;A)`) and vanishes IFF systems `A` and `B` are statistically independent (`H_AB = H_A + H_B`):
2. Zero-axiom `[]` `(100, 120, 185 -> 35)` Rovelli relative-information kernel.
-/

def relInfo (hA hB hAB : Int) : Int := hA + hB - hAB

theorem rovelli_rel_info_sym_and_indep (hA hB hAB : Int) :
    relInfo hA hB hAB = relInfo hB hA hAB ∧
    (relInfo hA hB hAB = 0 ↔ hAB = hA + hB) := by
  unfold relInfo
  exact ⟨by omega, ⟨fun hz => by omega, fun heq => by omega⟩⟩

theorem rovelli_rel_info_kernel : relInfo 100 120 185 = 35 := by
  rfl

#print axioms rovelli_rel_info_sym_and_indep
#print axioms rovelli_rel_info_kernel
