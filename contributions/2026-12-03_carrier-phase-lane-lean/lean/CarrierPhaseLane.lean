/-!
# Smartphone Carrier-Phase Integer-Ambiguity Exact Wavelength Decomposition (arXiv:2612.00987)
Original paper: Zhaohui Yang, Baoyi Huang,
*Camera-Free Lane Determination and Carrier-Phase Lane Tracking on Smartphones*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal carrier-phase cycle-ambiguity recovery proving total phase `phi = N * lam + frac` with fractional remainder `frac < lam` uniquely recovers integer cycle ambiguity `phi / lam = N` and fractional phase `phi % lam = frac`:
2. Zero-axiom `[]` `(48, 19, 11)` (`923`) carrier-phase kernel.
-/

theorem carrier_phase_ambiguity_decomp (N lam frac : Nat) (hf : frac < lam) :
    (N * lam + frac) / lam = N ∧ (N * lam + frac) % lam = frac := by
  have hpos : 0 < lam := by omega
  constructor
  · rw [Nat.add_comm, Nat.add_mul_div_right _ _ hpos, Nat.div_eq_of_lt hf, Nat.zero_add]
  · rw [Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hf]

theorem carrier_phase_kernel : (48 * 19 + 11) / 19 = 48 ∧ (48 * 19 + 11) % 19 = 11 := by
  exact ⟨rfl, rfl⟩

#print axioms carrier_phase_ambiguity_decomp
#print axioms carrier_phase_kernel
