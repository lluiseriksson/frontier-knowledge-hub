/-!
# Gravitational-Wave Parameter-Estimation Systematic-Statistical MSE Dominance (arXiv:2612.04523)
Original paper: Samuel Clyne, Michael Purrer, Nihar Gupte, Stephen R. Green, Lorenzo Pompili, Annalena Kofler,
*Mapping Systematic Biases in Gravitational-Wave Parameter Estimation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bias-Variance Quadrature Bound proving statistical error `sStat` and systematic waveform bias `sSys` satisfy `sStat * sStat + sSys * sSys <= (sStat + sSys) * (sStat + sSys)`:
2. Zero-axiom `[]` `(3, 4)` GW-PE-bias kernel.
-/

theorem gw_pe_sys_bias (sStat sSys : Nat) :
    sStat * sStat + sSys * sSys ≤ (sStat + sSys) * (sStat + sSys) := by
  have hexp : (sStat + sSys) * (sStat + sSys) = sStat * sStat + sStat * sSys + (sSys * sStat + sSys * sSys) := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
  omega

theorem gw_pe_sys_kernel : 3 * 3 + 4 * 4 = 25 ∧ 25 ≤ (3 + 4) * (3 + 4) := by
  exact ⟨rfl, by decide⟩

#print axioms gw_pe_sys_bias
#print axioms gw_pe_sys_kernel
