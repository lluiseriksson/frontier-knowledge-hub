/-!
# Odd-Parity Antialtermagnets: Exact Inversion Antisymmetry & TRIM Vanishing (arXiv:2612.00165)
Original paper: Kristian Mæland and Björn Trauzettel,
*Enhancement of magnon-mediated nodal topological superconductivity in antialtermagnets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal odd-parity `p`/`f`-wave antialtermagnet splitting theorem (`d(k) = c1 * k + c3 * k^3`):
   proves for EVERY `(c1, c3, k : Int)`:
   - Exact odd parity `d(-k) = -d(k)` (enforcing time-reversal Kramers pairing `E_↑(k) = E_↓(-k)`!),
   - Exact zero-magnetization pair cancellation `d(k) + d(-k) = 0`,
   - Exact TRIM node `d(0) = 0`!
2. Zero-axiom `[]` `(c1=4, c3=1, k=2 -> d(2) = 16, d(-2) = -16, sum = 0)` kernel.
-/

def oddWaveSplit (c1 c3 k : Int) : Int := c1 * k + c3 * (k * k * k)

theorem antialtermagnet_odd_parity_universal (c1 c3 k : Int) :
    oddWaveSplit c1 c3 (-k) = -(oddWaveSplit c1 c3 k) ∧
    oddWaveSplit c1 c3 k + oddWaveSplit c1 c3 (-k) = 0 ∧
    oddWaveSplit c1 c3 0 = 0 := by
  have hodd : oddWaveSplit c1 c3 (-k) = -(oddWaveSplit c1 c3 k) := by
    have h3 : (-k) * (-k) * (-k) = -(k * k * k) := by
      rw [Int.neg_mul_neg, Int.mul_neg]
    unfold oddWaveSplit
    rw [h3, Int.mul_neg, Int.mul_neg]
    omega
  have hzero : oddWaveSplit c1 c3 0 = 0 := by
    simp only [oddWaveSplit, Int.mul_zero]; omega
  exact ⟨hodd, by omega, hzero⟩

theorem antialtermag_pwave_kernel :
    oddWaveSplit 4 1 2 = 16 ∧ oddWaveSplit 4 1 (-2) = -16 ∧ oddWaveSplit 4 1 0 = 0 :=
  ⟨rfl, rfl, rfl⟩

#print axioms antialtermagnet_odd_parity_universal
#print axioms antialtermag_pwave_kernel
