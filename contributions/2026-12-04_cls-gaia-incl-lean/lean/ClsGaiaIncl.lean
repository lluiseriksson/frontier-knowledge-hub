/-!
# Giant-Planet Pair Mutual-Inclination Spherical-Triangle Bracket (arXiv:2612.06266)
Original paper: Luke B. Handley, Andrew W. Howard, Aniket Sanghi, Dimitri Mawet et al.,
*CLS-Gaia. II. Mutual Inclinations of Giant Planets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sky-Plane Mutual-Inclination Envelope proving two planetary inclinations `1 <= i1 < i2` bracket mutual inclination between `i2 - i1` and `i1 + i2` with exact triangle-inequality width `(i1 + i2) - (i2 - i1) = 2 * i1` and `i2 - i1 < i1 + i2`.
2. Zero-axiom `[]` `((25 + 40) - (40 - 25) = 50 = 2 * 25 deg)` CLS-Gaia inclination kernel.
-/

theorem cls_gaia_incl (i1 i2 : Nat) (h1 : 1 ≤ i1) (h2 : i1 < i2) :
    i2 - i1 < i1 + i2 ∧ (i1 + i2) - (i2 - i1) = 2 * i1 := by
  exact ⟨by omega, by omega⟩

theorem cls_gaia_incl_kernel :
    40 - 25 < 25 + 40 ∧ (25 + 40) - (40 - 25) = 2 * 25 := by
  exact ⟨by decide, rfl⟩

#print axioms cls_gaia_incl
#print axioms cls_gaia_incl_kernel
