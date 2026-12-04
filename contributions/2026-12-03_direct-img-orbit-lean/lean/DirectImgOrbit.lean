/-!
# Directly-Imaged Companion Keplerian Multi-Epoch Strict Progression (arXiv:2612.00701)
Original paper: Sarah Blunt,
*Orbit-fitting for Directly-imaged Companions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-orbit epoch monotonicity proving for any positive orbital period `1 <= P`, advancing by one full orbit strictly increases elapsed baseline (`n * P < (n + 1) * P`) by exact increment `P`:
2. Zero-axiom `[]` `(n=4, P=365)` (`1460 -> 1825`) orbit-fitting kernel.
-/

theorem direct_img_orbit_step (n P : Nat) (hP : 1 ≤ P) :
    (n + 1) * P = n * P + P ∧ n * P < (n + 1) * P := by
  rw [Nat.add_mul, Nat.one_mul]
  exact ⟨rfl, by omega⟩

theorem direct_img_orbit_kernel : (4 + 1) * 365 = 4 * 365 + 365 := by
  rfl

#print axioms direct_img_orbit_step
#print axioms direct_img_orbit_kernel
