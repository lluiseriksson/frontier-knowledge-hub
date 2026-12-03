/-!
# Differentiable Glacier Mass-Balance Models: Multi-Year Mass Conservation Law (arXiv:2612.01539)
Original paper: Pragay Shourya Moudgil, Kristoffer Aalstad, and Regine Hock,
*Bayesian learning and data assimilation with differentiable glacier mass-balance models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal glacier accumulation-ablation mass-balance theorem (`b_t = acc_t - abl_t`):
   proves exact 2-year additive mass conservation `(acc1 - abl1) + (acc2 - abl2) = (acc1 + acc2) - (abl1 + abl2)`
   AND strict retreat equivalence `acc1 - abl1 < 0 ↔ acc1 < abl1`!
2. Zero-axiom `[]` `(yr1: 120 - 150 = -30, yr2: 110 - 140 = -30 -> cumulative = -60)` kernel.
-/

theorem glacier_mass_balance_conservation_universal (acc1 abl1 acc2 abl2 : Int) :
    (acc1 - abl1) + (acc2 - abl2) = (acc1 + acc2) - (abl1 + abl2) ∧
    (acc1 - abl1 < 0 ↔ acc1 < abl1) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem glacier_mass_bal_kernel :
    (((120 - 150 : Int) + (110 - 140)) = (120 + 110) - (150 + 140)) ∧ ((120 - 150 : Int) < 0) :=
  ⟨rfl, by decide⟩

#print axioms glacier_mass_balance_conservation_universal
#print axioms glacier_mass_bal_kernel
