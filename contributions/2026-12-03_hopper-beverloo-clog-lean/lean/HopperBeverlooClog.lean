/-!
# Granular Hopper Clogging: Beverloo Effective-Orifice Monotonicity Theorem (arXiv:2612.04140)
Original paper: Julián Montero, Luis A. Pugnaloni, and C. Manuel Carlevaro,
*Effect of small circular grains on the clogging dynamics of polygonal particles*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Beverloo effective-orifice diameter theorem (`Deff = D - k * d`):
   for hopper orifice `D`, shape factor `k > 0`, and particle diameters `0 < d2 < d1` with `k * d1 < D`,
   proves strictly wider effective aperture `0 < D - k * d1 < D - k * d2 < D`!
2. Zero-axiom `[]` `(D = 40, k = 3, d1 = 4 -> Deff = 28 < 34 = Deff at d2 = 2)` kernel.
-/

theorem beverloo_effective_orifice_monotonicity_universal (D k d1 d2 : Nat)
    (hk : 0 < k) (hd2 : 0 < d2) (hd : d2 < d1) (hclear : k * d1 < D) :
    0 < D - k * d1 ∧ D - k * d1 < D - k * d2 ∧ D - k * d2 < D := by
  have h1 : 0 < k * d2 := Nat.mul_pos hk hd2
  have h2 : k * d2 < k * d1 := Nat.mul_lt_mul_of_pos_left hd hk
  exact ⟨by omega, by omega, by omega⟩

theorem hopper_beverloo_clog_kernel :
    (0 < 40 - 3 * 4) ∧ (40 - 3 * 4 < 40 - 3 * 2) ∧ (40 - 3 * 2 = 34) :=
  ⟨by decide, by decide, rfl⟩

#print axioms beverloo_effective_orifice_monotonicity_universal
#print axioms hopper_beverloo_clog_kernel
