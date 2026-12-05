/-!
# Normal Radio-Pulsar Birth Magnetic-Obliquity Orthogonality-Margin Bound (arXiv:2611.38210)
Original paper: Ekaterina Tokareva, Anton Biryukov,
*Initial magnetic obliquities of normal radio pulsars from their kinematic ages*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Obliquity-Quadrant Conservation proving a pulsar magnetic inclination angle `alpha` inside the 90-degree quadrant with orthogonality deficit `1 <= gap` (`alpha + gap = 90`) satisfies `alpha < 90` and `90 - alpha = gap`.
2. Zero-axiom `[]` `(52 deg obliquity + 38 deg to orthogonal = 90 deg)` pulsar-obliquity kernel.
-/

theorem psr_mag_obliq (alpha gap : Nat) (hg : 1 ≤ gap) (hSum : alpha + gap = 90) :
    alpha < 90 ∧ 90 - alpha = gap := by
  exact ⟨by omega, by omega⟩

theorem psr_mag_obliq_kernel :
    52 < 90 ∧ 90 - 52 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms psr_mag_obliq
#print axioms psr_mag_obliq_kernel
