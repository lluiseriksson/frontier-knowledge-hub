/-!
# StyleWarp Periodic Gait Phase-Wrapping Modular Invariance (arXiv:2612.06111)
Original paper: David Müller, Sammy Christen, Dario Mylonopoulos, Moritz Bächer,
*StyleWarp: Phase-Aligned Gait Models for Stylized, Velocity-Controllable Robot Locomotion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Periodic-Gait Phase Invariance proving advancing phase `phi` by any integer number `k` of stride cycles `P >= 1` leaves wrapped gait phase identically unchanged `(phi + k * P) % P = phi % P` inside `[0, P)`:
2. Zero-axiom `[]` `((35 + 4 * 100) % 100 = 35 % 100 = 35 < 100)` StyleWarp kernel.
-/

theorem stylewarp_gait (phi k P : Nat) (hP : 1 ≤ P) :
    (phi + k * P) % P = phi % P ∧ phi % P < P := by
  have h1 : (phi + k * P) % P = phi % P := Nat.add_mul_mod_self_right phi k P
  have h2 : phi % P < P := Nat.mod_lt phi (by omega)
  exact ⟨h1, h2⟩

theorem stylewarp_gait_kernel : (35 + 4 * 100) % 100 = 35 % 100 ∧ 35 % 100 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms stylewarp_gait
#print axioms stylewarp_gait_kernel
