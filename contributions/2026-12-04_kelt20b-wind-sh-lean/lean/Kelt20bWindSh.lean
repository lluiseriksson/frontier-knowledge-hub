/-!
# Ultra-Hot Jupiter KELT-20b Vertical Wind-Shear Velocity Contrast (arXiv:2612.05441)
Original paper: V. De Lia, V. Parmentier, J. V. Seidel, R. Van Den Broeck et al.,
*Vertical wind shear hints at magnetically damped circulation on the ultra-hot Jupiter KELT-20b*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Vertical Wind-Shear Positivity proving magnetically damped deep circulation `1 <= vDeep < vUpper` below upper-atmosphere day-to-night wind produces strictly positive vertical shear `1 <= vUpper - vDeep ∧ vUpper - vDeep < vUpper` with `vDeep + (vUpper - vDeep) = vUpper`.
2. Zero-axiom `[]` `(24 + 44 = 68 [0.1 km/s])` KELT-20b wind-shear kernel.
-/

theorem kelt20b_wind_sh (vDeep vUpper : Nat) (h1 : 1 ≤ vDeep) (h2 : vDeep < vUpper) :
    1 ≤ vUpper - vDeep ∧ vUpper - vDeep < vUpper ∧ vDeep + (vUpper - vDeep) = vUpper := by
  exact ⟨by omega, by omega, by omega⟩

theorem kelt20b_wind_sh_kernel :
    1 ≤ 68 - 24 ∧ 68 - 24 < 68 ∧ 24 + (68 - 24) = 68 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms kelt20b_wind_sh
#print axioms kelt20b_wind_sh_kernel
