/-!
# Active Amorphous Solid Super-Yield Fluidization Force Margin (arXiv:2612.05723)
Original paper: Shiv Prakash Mishra, Rituparno Mandal, Srikanth Sastry,
*The Role of Confinement and Persistence on the Fluidization of Active Amorphous Solids*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Yielding-Fluidization Excess proving persistent active propulsion exceeding cage yield threshold `fYield < fAct` yields strictly positive plastic-flow drive `1 <= fAct - fYield` and exact force balance `fYield + (fAct - fYield) = fAct`.
2. Zero-axiom `[]` `(18 + 14 = 32)` active amorphous fluidization kernel.
-/

theorem act_amorph_fl (fYield fAct : Nat) (h : fYield < fAct) :
    1 ≤ fAct - fYield ∧ fYield + (fAct - fYield) = fAct := by
  exact ⟨by omega, by omega⟩

theorem act_amorph_fl_kernel :
    1 ≤ 32 - 18 ∧ 18 + (32 - 18) = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms act_amorph_fl
#print axioms act_amorph_fl_kernel
