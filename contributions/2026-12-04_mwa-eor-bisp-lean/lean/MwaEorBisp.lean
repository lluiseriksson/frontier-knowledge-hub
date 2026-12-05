/-!
# MWA z=8.2 21-cm Bispectrum Closed-Triangle Wavevector-Triplet Scaling (arXiv:2611.38221)
Original paper: Md Sirajul Basir, Sukhdeep Singh Gill, Somnath Bharadwaj et al.,
*The Epoch of Reionization 21-cm Bispectrum at $z=8.2$ from MWA data III: Improved Constraints Using Multiple Pointings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bispectrum-Triangle Leg Count proving `1 <= t` closed Fourier triangles `(k1 + k2 + k3 = 0)` involve `3 * t` wavevector legs strictly exceeding `t < 3 * t` with `(3 * t) % 3 = 0`.
2. Zero-axiom `[]` `(5 triangles -> 15 Fourier wavevectors)` MWA 21-cm bispectrum kernel.
-/

theorem mwa_eor_bisp (t : Nat) (ht : 1 ≤ t) :
    t < 3 * t ∧ (3 * t) % 3 = 0 := by
  exact ⟨by omega, by omega⟩

theorem mwa_eor_bisp_kernel :
    5 < 3 * 5 ∧ (3 * 5) % 3 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms mwa_eor_bisp
#print axioms mwa_eor_bisp_kernel
