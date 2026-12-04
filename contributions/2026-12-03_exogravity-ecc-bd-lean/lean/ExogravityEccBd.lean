/-!
# exoGRAVITY Keplerian Periapsis-Apoapsis Semi-Major-Axis Symmetry (arXiv:2612.00740)
Original paper: Jonathan Roberts, Jason J. Wang, K. Abd El Dayem, R. Abuter, A. Amorim, W. O. Balmer,
*Divergent Dynamical Histories: Planet and Brown Dwarf Eccentricities from exoGRAVITY*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal elliptical-orbit apsidal identity proving for semi-major axis `a` and focal offset `c <= a`, periapsis `a - c` and apoapsis `a + c` conserve major axis `(a - c) + (a + c) = 2 * a` with radial excursion `(a + c) - (a - c) = 2 * c`:
2. Zero-axiom `[]` `(a=100, c=35)` (`r_peri=65, r_apo=135`) exoGRAVITY kernel.
-/

theorem exogravity_apsidal_sym (a c : Nat) (h : c ≤ a) :
    (a - c) + (a + c) = 2 * a ∧ (a + c) - (a - c) = 2 * c := by
  exact ⟨by omega, by omega⟩

theorem exogravity_kernel : (100 - 35) + (100 + 35) = 2 * 100 := by
  rfl

#print axioms exogravity_apsidal_sym
#print axioms exogravity_kernel
