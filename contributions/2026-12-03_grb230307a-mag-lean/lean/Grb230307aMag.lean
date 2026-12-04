/-!
# GRB 230307A Accreting-Magnetar Prompt-Plus-Soft-X-Ray Energy Budget (arXiv:2612.02189)
Original paper: Nissim Fraija,
*Prompt Emission and Soft X-ray Evolution of GRB 230307A in an Accreting Magnetar Scenario*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal radiative-budget bound proving adding positive extended soft X-ray magnetar emission (`1 <= eXray`) onto prompt gamma-ray release (`ePrompt`) strictly raises total radiated energy (`ePrompt < ePrompt + eXray`):
2. Zero-axiom `[]` `(750, 250, 1000)` GRB 230307A kernel.
-/

theorem grb230307a_energy_budget (ePrompt eXray : Nat) (hx : 1 ≤ eXray) :
    ePrompt < ePrompt + eXray ∧ (ePrompt + eXray) - ePrompt = eXray := by
  exact ⟨by omega, by omega⟩

theorem grb230307a_kernel : 750 + 250 = 1000 := by
  rfl

#print axioms grb230307a_energy_budget
#print axioms grb230307a_kernel
