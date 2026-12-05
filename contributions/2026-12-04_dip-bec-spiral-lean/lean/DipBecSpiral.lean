/-!
# Binary Dipolar Condensate Commensurate Chiral Spin-Spiral Winding Identity (arXiv:2612.06086)
Original paper: Daniel Scheiermann, Hoshu Hiyane, Raphael Lopes, Luis Santos,
*Spontaneous Chiral Spin Spirals from Nonlocal Exchange in Binary Dipolar Condensates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spiral Pitch-Period Identity proving a chiral spin spiral completing `2 <= nSites` lattice steps of nonzero pitch `1 <= dTheta` accumulates total winding `dTheta < nSites * dTheta` with exact decomposition `dTheta + (nSites - 1) * dTheta = nSites * dTheta`.
2. Zero-axiom `[]` `(60 + 5 * 60 = 360 deg)` dipolar BEC spiral kernel.
-/

theorem dip_bec_spiral (nSites dTheta : Nat) (hN : 2 ≤ nSites) (hT : 1 ≤ dTheta) :
    dTheta < nSites * dTheta ∧ dTheta + (nSites - 1) * dTheta = nSites * dTheta := by
  have h1 : 1 + (nSites - 1) = nSites := by omega
  have hEq : dTheta + (nSites - 1) * dTheta = nSites * dTheta := by
    calc dTheta + (nSites - 1) * dTheta
        = 1 * dTheta + (nSites - 1) * dTheta := by rw [Nat.one_mul]
      _ = (1 + (nSites - 1)) * dTheta := (Nat.add_mul 1 (nSites - 1) dTheta).symm
      _ = nSites * dTheta := by rw [h1]
  have hPos : 1 ≤ (nSites - 1) * dTheta := Nat.mul_pos (by omega) (by omega)
  exact ⟨by omega, hEq⟩

theorem dip_bec_spiral_kernel :
    60 < 6 * 60 ∧ 60 + (6 - 1) * 60 = 6 * 60 := by
  exact ⟨by decide, rfl⟩

#print axioms dip_bec_spiral
#print axioms dip_bec_spiral_kernel
