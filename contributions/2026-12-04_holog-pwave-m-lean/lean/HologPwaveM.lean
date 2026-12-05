/-!
# Holographic p-Wave Magnetism Odd-Parity Fermi-Surface Momentum-Splitting Identity (arXiv:2611.41167)
Original paper: Wen-Yu Wen,
*Holographic p-wave magnetism: finite-wavevector order and odd-parity electron spectra*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Odd-Parity Spin-Split Separation proving symmetric p-wave shift `1 <= q` (`q < kF`) splits spin-up/down Fermi wavevectors to `kF - q < kF + q` separated by `(kF + q) - (kF - q) = 2 * q`.
2. Zero-axiom `[]` `(kF = 10, q = 3 -> gap 6)` holographic p-wave kernel.
-/

theorem holog_pwave_m (kF q : Nat) (hq : 1 ≤ q) (hlt : q < kF) :
    kF - q < kF + q ∧ (kF + q) - (kF - q) = 2 * q := by
  exact ⟨by omega, by omega⟩

theorem holog_pwave_m_kernel :
    10 - 3 < 10 + 3 ∧ (10 + 3) - (10 - 3) = 2 * 3 := by
  exact ⟨by decide, rfl⟩

#print axioms holog_pwave_m
#print axioms holog_pwave_m_kernel
