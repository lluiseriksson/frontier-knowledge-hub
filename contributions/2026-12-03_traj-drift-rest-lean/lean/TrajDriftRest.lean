/-!
# Trajectory-Drift Spatially Adaptive Image-Restoration Compute Dominance (arXiv:2612.02943)
Original paper: Qi Yu, Hanlin Wu, Xiaohui Sun,
*Trajectory Drift Guides Dynamic Inference for Image Restoration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal adaptive-schedule savings proving allocating fewer steps (`sE < sH`) to `1 <= nE` low-drift spatial regions strictly beats a shared uniform high-step schedule (`nE * sE + nH * sH < (nE + nH) * sH`):
2. Zero-axiom `[]` `(40, 24, 4, 16)` dynamic-restoration kernel.
-/

theorem traj_drift_adaptive_savings (nE nH sE sH : Nat) (hn : 1 ≤ nE) (hs : sE < sH) :
    nE * sE + nH * sH < (nE + nH) * sH := by
  have hlt : nE * sE < nE * sH := Nat.mul_lt_mul_of_pos_left hs (by omega)
  have hexp : (nE + nH) * sH = nE * sH + nH * sH := Nat.add_mul nE nH sH
  omega

theorem traj_drift_kernel : 40 * 4 + 24 * 16 = 544 ∧ (40 + 24) * 16 = 1024 := by
  exact ⟨rfl, rfl⟩

#print axioms traj_drift_adaptive_savings
#print axioms traj_drift_kernel
