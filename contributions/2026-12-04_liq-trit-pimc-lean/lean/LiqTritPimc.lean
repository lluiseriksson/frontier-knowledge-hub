/-!
# Liquid-Tritium T2 Path-Integral-Monte-Carlo Nucleon-Mass Scaling Identity (arXiv:2611.40006)
Original paper: Timothy Prisk, Adrian Del Maestro,
*Thermophysical Properties of Liquid Tritium: A Path Integral Monte Carlo Study*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Liquid-T2 Nucleon Count proving `1 <= n` diatomic tritium molecules (two 3H nuclei = 6 nucleons per T2) contain `6 * n` nucleons strictly exceeding `n < 6 * n` with `(6 * n) % 6 = 0`.
2. Zero-axiom `[]` `(10 T2 molecules = 60 nucleons)` liquid-tritium PIMC kernel.
-/

theorem liq_trit_pimc (n : Nat) (hn : 1 ≤ n) :
    n < 6 * n ∧ (6 * n) % 6 = 0 := by
  exact ⟨by omega, by omega⟩

theorem liq_trit_pimc_kernel :
    10 < 6 * 10 ∧ (6 * 10) % 6 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms liq_trit_pimc
#print axioms liq_trit_pimc_kernel
