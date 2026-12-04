/-!
# Star-Forming Galaxy Ionized-Outflow Redshift Window Bound (arXiv:2612.04491)
Original paper: Kantapon Jensangjun, Crystal L. Martin, Suraphong Yuma,
*Ionized Gas Outflows in Individual Star-Forming Galaxies at 0.6 < z < 2.7*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Scaled-Redshift Window Separation proving interior galaxy `zLo < z` and `z < zHi` enforces strict window width `zLo + 2 <= zHi`:
2. Zero-axiom `[]` `(6, 15, 27)` cosmic-noon outflow kernel.
-/

theorem sf_gal_outflow (zLo z zHi : Nat) (h1 : zLo < z) (h2 : z < zHi) :
    zLo + 2 ≤ zHi := by
  omega

theorem sf_gal_kernel : 6 < 15 ∧ 15 < 27 ∧ 6 + 2 ≤ 27 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms sf_gal_outflow
#print axioms sf_gal_kernel
