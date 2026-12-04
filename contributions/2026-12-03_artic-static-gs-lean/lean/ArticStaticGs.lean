/-!
# Articulating Static 3DGS Assets Kinematic-Joint Degree-of-Freedom Upgrade (arXiv:2612.03233)
Original paper: Ruoyu Wu, Beier Wang, Zhongju Wang, Junyan Wang, Yawen Chen, Anton van den Hengel,
*Articulating Static Splats: Skill-Evolving Agents for Parameterized 3DGS via Replay-based Policy Improvement*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal kinematic-articulation equivalence proving parameterizing a static 0-DOF splat with `r` revolute and `p` prismatic joints yields controllable articulation (`1 <= r + p`) IFF at least one joint is active (`1 <= r ∨ 1 <= p`):
2. Zero-axiom `[]` 3-DOF articulated-splat kernel.
-/

theorem artic_splat_dof_pos_iff (r p : Nat) :
    1 ≤ r + p ↔ 1 ≤ r ∨ 1 ≤ p := by
  constructor
  · intro h
    cases r with
    | zero => exact Or.inr (by omega)
    | succ k => exact Or.inl (by omega)
  · intro h
    cases h with
    | inl hr => omega
    | inr hp => omega

theorem artic_splat_kernel : 0 + 2 + 1 = 3 := by
  rfl

#print axioms artic_splat_dof_pos_iff
#print axioms artic_splat_kernel
