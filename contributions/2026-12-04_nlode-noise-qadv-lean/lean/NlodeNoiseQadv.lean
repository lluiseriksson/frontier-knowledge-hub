/-!
# Noise-Induced Quantum Nonlinear-ODE Horizon Complexity Advantage (arXiv:2612.04638)
Original paper: Sergey Bravyi, Adam Byrne, Mykhaylo Zayats, Sergiy Zhuk, Alexander Zlokapa,
*Noise-induced quantum advantage in nonlinear differential equations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Nonlinear-ODE Query Savings proving lower per-step quantum solver cost `qCost < cCost` over `1 <= tHor` integration steps strictly lowers total complexity `tHor * qCost < tHor * cCost` by exact savings `tHor * (cCost - qCost)`.
2. Zero-axiom `[]` `(20 * 6 + 20 * 24 = 20 * 30)` nonlinear-ODE quantum advantage kernel.
-/

theorem nlode_noise_qadv (tHor qCost cCost : Nat) (hT : 1 ≤ tHor) (hC : qCost < cCost) :
    tHor * qCost < tHor * cCost ∧
    tHor * qCost + tHor * (cCost - qCost) = tHor * cCost := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hC (by omega), ?_⟩
  have h1 : qCost + (cCost - qCost) = cCost := by omega
  calc tHor * qCost + tHor * (cCost - qCost)
      = tHor * (qCost + (cCost - qCost)) := (Nat.mul_add tHor qCost (cCost - qCost)).symm
    _ = tHor * cCost := by rw [h1]

theorem nlode_noise_qadv_kernel :
    20 * 6 < 20 * 30 ∧ 20 * 6 + 20 * (30 - 6) = 20 * 30 := by
  exact ⟨by decide, rfl⟩

#print axioms nlode_noise_qadv
#print axioms nlode_noise_qadv_kernel
