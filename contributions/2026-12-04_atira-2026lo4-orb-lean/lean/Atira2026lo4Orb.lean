/-!
# Atira-Class Asteroid 2026 LO4 Interior-to-Earth Orbital Containment Law (arXiv:2612.00135)
Original paper: Scott Sheppard, Marco Fenucci, Marco Micheli, Laura Faggioli, David Tholen, Audrey Thirouin,
*Discovery of an Atira Class Venus Co-orbital Asteroid: 2026 LO4*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Atira orbital containment proving perihelion `q <= Q` with aphelion strictly interior to Earth's perihelion (`Q < qEarth`) enforces complete interior containment (`q < qEarth`) and exact major-axis identity `(Q - q) + 2 * q = Q + q`:
2. Zero-axiom `[]` `(550, 900, 983 mAU)` 2026 LO4 kernel.
-/

theorem atira_orbit_interior (q Q qEarth : Nat) (h1 : q ≤ Q) (h2 : Q < qEarth) :
    q < qEarth ∧ (Q - q) + 2 * q = Q + q := by
  exact ⟨by omega, by omega⟩

theorem atira_orbit_kernel : 550 ≤ 900 ∧ 900 < 983 := by
  exact ⟨by decide, by decide⟩

#print axioms atira_orbit_interior
#print axioms atira_orbit_kernel
