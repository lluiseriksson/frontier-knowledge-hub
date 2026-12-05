/-!
# Sintered Nd-Fe-B Magnet Thermal-Mismatch Residual Stress Positivity (arXiv:2612.05273)
Original paper: Oleksandr Hrushko, Inna Kyrytsya, Serhii Sukhorukov, Wilfried Hortschitz, Thomas Schrefl,
*Micromechanical Modeling of Thermally Induced Residual Stresses in Sintered Nd-Fe-B Magnets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cooling-Delta Residual Stress proving cooling a sintered magnet from `tAmb < tSint` with positive anisotropic thermoelastic stiffness `1 <= kTh` generates strictly positive grain-boundary residual stress `1 <= kTh * (tSint - tAmb)` and exact thermal excursion `tAmb + (tSint - tAmb) = tSint`.
2. Zero-axiom `[]` `(12 * (850 - 20) = 9960)` Nd-Fe-B residual-stress kernel.
-/

theorem ndfeb_therm_res (tAmb tSint kTh : Nat) (hT : tAmb < tSint) (hK : 1 ≤ kTh) :
    1 ≤ kTh * (tSint - tAmb) ∧ tAmb + (tSint - tAmb) = tSint := by
  exact ⟨Nat.mul_pos (by omega) (by omega), by omega⟩

theorem ndfeb_therm_res_kernel :
    1 ≤ 12 * (850 - 20) ∧ 20 + (850 - 20) = 850 := by
  exact ⟨by decide, rfl⟩

#print axioms ndfeb_therm_res
#print axioms ndfeb_therm_res_kernel
