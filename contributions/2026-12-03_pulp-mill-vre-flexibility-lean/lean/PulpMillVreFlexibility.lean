/-!
# Integrated Pulp & Paper Mill VRE Design & Flexibility CAPEX Offset (arXiv:2612.04172)
Original paper: Ariana Y. Ojeda-Paredes and Manuel Dahmen,
*Optimal design and flexible operation of an integrated pulp and paper mill and
its local energy supply system*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal flexibility CAPEX-offset net-savings monotonicity: when oversizing
   CAPEX offsets fraction `r / D` (`0 <= r1 < r2 < D`) of electricity savings `S > 0`,
   net annualized savings remain strictly positive `0 < (D - r2) * S < (D - r1) * S`.
2. Universal 2-period cyclic battery/steam storage energy balance:
   `((E0 + c1 - d1) + c2 - d2 = E0) <-> (c1 + c2 = d1 + d2)`.
3. Zero-axiom `[]` `25%--68%` CAPEX offset & `(43 > 17 > 3 EUR/t)` grade savings kernel.
-/

theorem flexibility_capex_offset_net_savings_universal (D r1 r2 S : Int)
    (hS : 0 < S) (hr : r1 < r2) (hD : r2 < D) :
    0 < (D - r2) * S ∧ (D - r2) * S < (D - r1) * S := by
  have hp1 : 0 < (D - r2) * S := Int.mul_pos (by omega) hS
  have hp2 : (D - r2) * S < (D - r1) * S := Int.mul_lt_mul_of_pos_right (by omega) hS
  exact ⟨hp1, hp2⟩

theorem mill_storage_cyclic_energy_balance_universal (E0 c1 d1 c2 d2 : Int) :
    (((E0 + c1 - d1) + c2 - d2) = E0) ↔ (c1 + c2 = d1 + d2) := by
  exact ⟨by omega, by omega⟩

theorem pulp_mill_vre_flexibility_kernel :
    ((100 - 68 : Int) * 100 = 3200) ∧
    ((100 - 25 : Int) * 100 = 7500) ∧
    ((3200 : Int) < 7500) ∧
    ((3 : Int) < 17 ∧ (17 : Int) < 43) :=
  ⟨rfl, rfl, by decide, ⟨by decide, by decide⟩⟩

#print axioms flexibility_capex_offset_net_savings_universal
#print axioms mill_storage_cyclic_energy_balance_universal
#print axioms pulp_mill_vre_flexibility_kernel
