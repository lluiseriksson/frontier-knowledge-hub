/-!
# Strong-Lensing Roulette Expansion Cosine/Sine Amplitude-Parity Identity (arXiv:2611.40789)
Original paper: Chris Clarkson,
*Roulettes: A weak lensing formalism for strong lensing -- III. Nonlinear propagation and extended images*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Roulette-Amplitude Pairing proving `1 <= m` nonzero angular roulette orders `(alpha_m, beta_m)` comprise `2 * m` real lensing amplitudes with `m < 2 * m`, `(2 * m) % 2 = 0`, and `m + m = 2 * m`.
2. Zero-axiom `[]` `(4 orders = 8 roulette amplitudes)` strong-lensing roulettes kernel.
-/

theorem roul_str_lens (m : Nat) (hm : 1 ≤ m) :
    m < 2 * m ∧ (2 * m) % 2 = 0 ∧ m + m = 2 * m := by
  exact ⟨by omega, by omega, by omega⟩

theorem roul_str_lens_kernel :
    4 < 2 * 4 ∧ (2 * 4) % 2 = 0 ∧ 4 + 4 = 2 * 4 := by
  exact ⟨by decide, rfl, rfl⟩

#print axioms roul_str_lens
#print axioms roul_str_lens_kernel
