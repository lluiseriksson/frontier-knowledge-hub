/-!
# Generative 3D Test-Time Redrafting vs Full-Resampling Dominance (arXiv:2612.01457)
Original paper: Xinrun Li, Jianyun Xu, Xingliang Liu, Xianming Zeng, Su Wang, Varun Ojha,
*Redraft, Don't Resample: When Test-Time Compute Scales in Generative 3D Reconstruction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal test-time redraft dominance proving running one initial 3D pass `cInit` plus `1 <= K` cheaper redrafts (`cRed < cInit`) strictly beats `K + 1` full resamplings (`cInit + K * cRed < (K + 1) * cInit`):
2. Zero-axiom `[]` `(100, 4, 20)` Redraft-3D kernel.
-/

theorem redraft_3d_cost_dom (cInit K cRed : Nat) (hK : 1 ≤ K) (hc : cRed < cInit) :
    cInit + K * cRed < (K + 1) * cInit := by
  rw [Nat.add_mul, Nat.one_mul]
  have h1 : K * cRed < K * cInit := Nat.mul_lt_mul_of_pos_left hc (by omega)
  omega

theorem redraft_3d_kernel : 100 + 4 * 20 = 180 ∧ (4 + 1) * 100 = 500 := by
  exact ⟨rfl, rfl⟩

#print axioms redraft_3d_cost_dom
#print axioms redraft_3d_kernel
