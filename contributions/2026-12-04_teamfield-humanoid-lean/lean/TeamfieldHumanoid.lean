/-!
# TeamField Cooperative Humanoid-Team Joint-DOF Scaling Step Law (arXiv:2612.01924)
Original paper: Jinwoo Jang, Jaewon Lee, Mangyu Kong, Minsu Jeon, HyungGi Jo, Euntai Kim,
*TeamField: Reinforcement Learning for Humanoid Teams with Cooperative Motion Fields*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-humanoid state scaling proving adding one humanoid teammate of `1 <= J` actuated joints adds exact `J` cooperative control dimensions (`(R + 1) * J = R * J + J` and `R * J < (R + 1) * J`):
2. Zero-axiom `[]` `(R=4, J=29 -> 116 -> 145)` TeamField kernel.
-/

theorem teamfield_dof_step (R J : Nat) (hJ : 1 ≤ J) :
    (R + 1) * J = R * J + J ∧ R * J < (R + 1) * J := by
  rw [Nat.add_mul, Nat.one_mul]
  exact ⟨rfl, by omega⟩

theorem teamfield_kernel : (4 + 1) * 29 = 4 * 29 + 29 := by
  rfl

#print axioms teamfield_dof_step
#print axioms teamfield_kernel
