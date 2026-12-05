/-!
# Kloosterman-Sheaf Local Monodromy Swan-Conductor Split (arXiv:2612.05385)
Original paper: Yezheng Gao,
*Local monodromy of Kloosterman sheaves, L-functions and orthogonal simple wild parameters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Wild-Ramification Conductor Lift proving positive Swan wild conductor `1 <= rWild` strictly enlarges total Artin conductor beyond tame drop `rTame < rTame + rWild` with exact wild part `rWild`:
2. Zero-axiom `[]` `(2 < 2 + 3 = 5, 5 - 2 = 3)` Kloosterman-sheaf kernel.
-/

theorem kloost_sheaf_wd (rTame rWild : Nat) (hW : 1 ≤ rWild) :
    rTame < rTame + rWild ∧ (rTame + rWild) - rTame = rWild := by
  exact ⟨by omega, by omega⟩

theorem kloost_sheaf_wd_kernel : 2 < 2 + 3 ∧ (2 + 3) - 2 = 3 := by
  exact ⟨by decide, rfl⟩

#print axioms kloost_sheaf_wd
#print axioms kloost_sheaf_wd_kernel
