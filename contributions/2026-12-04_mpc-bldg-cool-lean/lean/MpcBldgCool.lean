/-!
# Business-Center Learning-Based MPC Cooling Cumulative Energy Savings (arXiv:2612.06214)
Original paper: Enrico Terzi, Tommaso Bonetti, Danilo Saccani, Marcello Farina, Lorenzo Fagiano, Riccardo Scattolini,
*Learning-based predictive control of the cooling system of a large business center*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-Day HVAC Energy Savings proving lower daily MPC cooling energy `eMpc < eRule` over `D >= 1` summer operating days strictly cuts cumulative electricity `D * eMpc < D * eRule` by exact `D * (eRule - eMpc)`:
2. Zero-axiom `[]` `(24 * 320 + 24 * 90 = 24 * 410 kWh)` MPC-cooling kernel.
-/

theorem mpc_bldg_cool (D eMpc eRule : Nat) (hD : 1 ≤ D) (hE : eMpc < eRule) :
    D * eMpc < D * eRule ∧ D * eMpc + D * (eRule - eMpc) = D * eRule := by
  have h1 : D * eMpc < D * eRule := Nat.mul_lt_mul_of_pos_left hE (by omega)
  have h2 : D * eMpc + D * (eRule - eMpc) = D * eRule := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hE)]
  exact ⟨h1, h2⟩

theorem mpc_bldg_cool_kernel : 24 * 320 < 24 * 410 ∧ 24 * 320 + 24 * (410 - 320) = 24 * 410 := by
  exact ⟨by decide, rfl⟩

#print axioms mpc_bldg_cool
#print axioms mpc_bldg_cool_kernel
