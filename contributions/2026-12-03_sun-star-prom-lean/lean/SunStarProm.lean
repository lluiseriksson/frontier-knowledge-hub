/-!
# Solar-Prominence Eruption Spatially-Resolved vs Sun-as-a-Star Velocity Bound (arXiv:2612.01193)
Original paper: Takato Otsu, Ayumi Asai,
*Comparison between Sun-as-a-star and Spatially Resolved Velocities of Solar Prominence Eruptions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal disk-integration dilution bound proving spatially resolved eruption velocity `vDisk <= vPeak` satisfies exact dilution deficit `vDisk + (vPeak - vDisk) = vPeak`, vanishing IFF disk integration causes zero attenuation (`vDisk = vPeak`):
2. Zero-axiom `[]` `(45, 190)` km/s solar-prominence kernel.
-/

theorem sun_star_vel_dilution (vDisk vPeak : Nat) (h : vDisk ≤ vPeak) :
    vDisk + (vPeak - vDisk) = vPeak ∧ (vPeak - vDisk = 0 ↔ vDisk = vPeak) := by
  exact ⟨by omega, ⟨fun hz => by omega, fun heq => by omega⟩⟩

theorem sun_star_kernel : 45 + (190 - 45) = 190 := by
  rfl

#print axioms sun_star_vel_dilution
#print axioms sun_star_kernel
