/-!
# Distinct Spectral-Component Coefficient Separation Identity (arXiv:2612.05565)
Original paper: Sunho Lee, Pureum Kim, Hae Beom Lee, Kyong Hwan Jin,
*Spectral Components Require Distinct Coefficients*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Distinct-Coefficient Spectral Excess proving assigning distinct weights `c1 > c2` to active band `s1 >= 1` strictly separates the weighted spectrum from shared coefficient `c2 * (s1 + s2)` by exact excess `(c1 - c2) * s1`:
2. Zero-axiom `[]` `(5*10 + 2*6 = 2*(10+6) + 3*10)` spectral-band kernel.
-/

theorem spec_comp_coeff (c1 c2 s1 s2 : Nat) (hC : c2 < c1) (hS : 1 ≤ s1) :
    c2 * (s1 + s2) < c1 * s1 + c2 * s2 ∧
    c1 * s1 + c2 * s2 = c2 * (s1 + s2) + (c1 - c2) * s1 := by
  have hDiff : (c1 - c2) * s1 + c2 * s1 = c1 * s1 := by
    rw [← Nat.add_mul, Nat.sub_add_cancel (Nat.le_of_lt hC)]
  have hPos : 1 ≤ (c1 - c2) * s1 := by
    have hA : 1 * 1 ≤ (c1 - c2) * s1 := Nat.mul_le_mul (by omega) hS
    omega
  have hDist : c2 * (s1 + s2) = c2 * s1 + c2 * s2 := Nat.mul_add c2 s1 s2
  exact ⟨by omega, by omega⟩

theorem spec_comp_coeff_kernel :
    2 * (10 + 6) < 5 * 10 + 2 * 6 ∧ 5 * 10 + 2 * 6 = 2 * (10 + 6) + (5 - 2) * 10 := by
  exact ⟨by decide, rfl⟩

#print axioms spec_comp_coeff
#print axioms spec_comp_coeff_kernel
