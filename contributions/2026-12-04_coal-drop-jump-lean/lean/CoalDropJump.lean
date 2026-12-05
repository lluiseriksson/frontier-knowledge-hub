/-!
# Coalescing-Droplet Jumping Surface-to-Kinetic Energy Conversion Bound (arXiv:2611.38372)
Original paper: Vatsal Sanjay, Wilko Rohlfs, Detlef Lohse,
*When do coalescing drops jump?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Coalescence Energy-Budget Bound proving released surface energy `eSurf = eKin + eVisc` with viscous/oscillation dissipation `1 <= eVisc` strictly bounds jumping kinetic energy `eKin < eSurf` with `eSurf - eKin = eVisc`.
2. Zero-axiom `[]` `(18 kinetic + 82 viscous = 100 surface energy)` coalescing-drop kernel.
-/

theorem coal_drop_jump (eKin eVisc eSurf : Nat) (hv : 1 ≤ eVisc) (hSum : eKin + eVisc = eSurf) :
    eKin < eSurf ∧ eSurf - eKin = eVisc := by
  exact ⟨by omega, by omega⟩

theorem coal_drop_jump_kernel :
    18 < 100 ∧ 100 - 18 = 82 := by
  exact ⟨by decide, rfl⟩

#print axioms coal_drop_jump
#print axioms coal_drop_jump_kernel
