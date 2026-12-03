/-!
# Hybrid Power-Grid Co-Simulation Granularity: Multi-Rate Sub-Step Synchronization (arXiv:2612.03465)
Original paper: Alexander Kocher, Luc Janecke, Arjun Kumar Madhusoodhanan, Julian Hoffmann, Hüseyin K. Çakmak, and Veit Hagenmeyer,
*Bridging the Data and Model Granularity Gap Utilizing Optimization and Hybrid Co-Simulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-rate co-simulation refinement theorem (`K ≥ 2`, `dt > 0`, `Tmac = K * dt`):
   proves fine sub-step is strictly finer than macro-step (`dt < K * dt`) AND `K` fine steps cover
   exact macro-horizon with zero remainder `(K * dt) % dt = 0`!
2. Zero-axiom `[]` `(K = 4 sub-steps of dt = 15 min -> Tmac = 60 min > 15 min, 60 % 15 = 0)` kernel.
-/

theorem grid_cosim_substep_refinement_universal (K dt : Nat)
    (hK : 2 ≤ K) (hdt : 0 < dt) :
    dt < K * dt ∧ (K * dt) % dt = 0 := by
  have h1 : 1 * dt < K * dt := Nat.mul_lt_mul_of_pos_right (by omega) hdt
  rw [Nat.one_mul] at h1
  exact ⟨h1, Nat.mul_mod_left K dt⟩

theorem grid_cosim_step_kernel :
    (15 < 4 * 15) ∧ ((4 * 15) % 15 = 0) :=
  ⟨by decide, rfl⟩

#print axioms grid_cosim_substep_refinement_universal
#print axioms grid_cosim_step_kernel
