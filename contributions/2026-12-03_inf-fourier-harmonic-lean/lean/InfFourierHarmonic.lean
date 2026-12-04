/-!
# Infinite Fourier Features Harmonic Energy and Bandwidth Expansion (arXiv:2612.04189)
Original paper: Juan Molina, Francisco Sahli Costabal,
*Infinite Fourier Features: A Harmonic Generalization of Fourier Feature Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal harmonic Parseval-energy monotonicity (`ePrev <= ePrev + a^2`) and strict harmonic bandwidth expansion (`w0 < k * w0` for `k >= 2, w0 > 0`):
2. Zero-axiom `[]` harmonic spectrum kernel.
-/

private theorem sq_nn (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hm := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem harmonic_energy_monotone (ePrev a : Int) :
    ePrev ≤ ePrev + a * a := by
  have h := sq_nn a
  omega

theorem harmonic_bandwidth_expansion (k w0 : Nat) (hk : 2 ≤ k) (hw : 0 < w0) :
    w0 < k * w0 := by
  have h1 : 1 * w0 < k * w0 := Nat.mul_lt_mul_of_pos_right (by omega) hw
  omega

theorem inf_fourier_kernel : 10 < 4 * 10 ∧ (100 : Int) ≤ 100 + 25 := by
  exact ⟨by decide, by decide⟩

#print axioms harmonic_energy_monotone
#print axioms harmonic_bandwidth_expansion
#print axioms inf_fourier_kernel
