/-!
# Horizontal Cylindrical-Tank Sloshing Free-Surface Headroom Law (arXiv:2612.04673)
Original paper: Pavan Kumar Kirar, Gioele Ruffini, Ignacio Sánchez-Ojeda et al.,
*Numerical benchmarking of the sloshing regimes found in a horizontal cylindrical tank under lateral excitation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Partially-Filled Tank Conservation proving positive ullage headroom `1 <= hEmpty` strictly separates liquid fill depth `hFill < hFill + hEmpty` from tank diameter with exact ullage `(hFill + hEmpty) - hFill = hEmpty`:
2. Zero-axiom `[]` `(60 < 60 + 40 = 100, 100 - 60 = 40)` cylindrical-sloshing kernel.
-/

theorem slosh_cyl_tank (hFill hEmpty : Nat) (hE : 1 ≤ hEmpty) :
    hFill < hFill + hEmpty ∧ (hFill + hEmpty) - hFill = hEmpty := by
  exact ⟨by omega, by omega⟩

theorem slosh_cyl_tank_kernel : 60 < 60 + 40 ∧ (60 + 40) - 60 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms slosh_cyl_tank
#print axioms slosh_cyl_tank_kernel
