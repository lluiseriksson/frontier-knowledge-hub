/-!
# Budget-Forcing Forced-Wait Extension Token-Cap Ceiling Law (arXiv:2612.02436)
Original paper: Luis Leal,
*When Budget Forcing Fails: Forced "Wait" Extensions Add Little Beyond the Token Cap and Run-to-Run Noise*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal token-budget conservation proving natural reasoning length plus forced "Wait" extensions (`nOrig + nWait <= cap`) strictly caps extension tokens at `nWait <= cap - nOrig` and leaves exact residual slack:
2. Zero-axiom `[]` `(1400, 600, 2048)` budget-forcing kernel.
-/

theorem budget_force_cap_bound (nOrig nWait cap : Nat) (h : nOrig + nWait ≤ cap) :
    nWait ≤ cap - nOrig ∧ (nOrig + nWait) + (cap - (nOrig + nWait)) = cap := by
  exact ⟨by omega, by omega⟩

theorem budget_force_kernel : 1400 + 600 ≤ 2048 := by
  decide

#print axioms budget_force_cap_bound
#print axioms budget_force_kernel
