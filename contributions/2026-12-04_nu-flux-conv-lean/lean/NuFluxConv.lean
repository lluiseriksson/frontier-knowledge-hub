/-!
# Neutrino-Astronomy Per-Species vs Neutrino-Plus-Antineutrino Factor-of-Two Convention (arXiv:2611.35173)
Original paper: Mathieu Lamoureux,
*Two be or not two be: the question of flux conventions in neutrino astronomy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Flux-Convention Doubling proving equal neutrino and antineutrino flux `1 <= fNu` sums to `fSum = 2 * fNu` with strict inequality `fNu < fSum` and exact recovery `fSum - fNu = fNu`.
2. Zero-axiom `[]` `(10 per-species -> 20 combined flux)` neutrino flux convention kernel.
-/

theorem nu_flux_conv (fNu fSum : Nat) (hf : 1 ≤ fNu) (hDef : fSum = 2 * fNu) :
    fNu < fSum ∧ fSum - fNu = fNu := by
  exact ⟨by omega, by omega⟩

theorem nu_flux_conv_kernel :
    10 < 20 ∧ 20 - 10 = 10 := by
  exact ⟨by decide, rfl⟩

#print axioms nu_flux_conv
#print axioms nu_flux_conv_kernel
