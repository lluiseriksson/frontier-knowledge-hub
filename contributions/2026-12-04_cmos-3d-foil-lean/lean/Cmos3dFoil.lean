/-!
# 3D Stacked Flexible-Foil CMOS Circuit Integration Density Gain (arXiv:2612.05661)
Original paper: Agata Piacentini, Dmitry K. Polyushkin, Fatemeh Khorramshahi, Burkay Uzlu, Alexander Löwen, Prabhat Kumar Dubey, Holger Kalisch, Michael Heuken, Andrei Vescan, Zhenxing Wang, Max C. Lemme, Gianluca Fiori, Tapio Mäkelä, Sanna Arpiainen, Karl-Magnus Persson, Thomas Mueller, Daniel Neumaier,
*Three-dimensional integration of complementary metal-oxide-semiconductor circuits by stacking flexible foils*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-Tier Stacking Gain proving stacking `2 <= nTiers` flexible CMOS foils with `1 <= dTier` devices per footprint strictly multiplies areal device count `dTier < nTiers * dTier` with exact excess `dTier + (nTiers - 1) * dTier = nTiers * dTier`.
2. Zero-axiom `[]` `(120 + 3 * 120 = 4 * 120)` 3D foil CMOS kernel.
-/

theorem cmos_3d_foil (nTiers dTier : Nat) (hN : 2 ≤ nTiers) (hD : 1 ≤ dTier) :
    dTier < nTiers * dTier ∧ dTier + (nTiers - 1) * dTier = nTiers * dTier := by
  have h1 : 1 + (nTiers - 1) = nTiers := by omega
  have hEq : dTier + (nTiers - 1) * dTier = nTiers * dTier := by
    calc dTier + (nTiers - 1) * dTier
        = 1 * dTier + (nTiers - 1) * dTier := by rw [Nat.one_mul]
      _ = (1 + (nTiers - 1)) * dTier := (Nat.add_mul 1 (nTiers - 1) dTier).symm
      _ = nTiers * dTier := by rw [h1]
  refine ⟨?_, hEq⟩
  have hPos : 1 ≤ (nTiers - 1) * dTier := Nat.mul_pos (by omega) (by omega)
  omega

theorem cmos_3d_foil_kernel :
    120 < 4 * 120 ∧ 120 + (4 - 1) * 120 = 4 * 120 := by
  exact ⟨by decide, rfl⟩

#print axioms cmos_3d_foil
#print axioms cmos_3d_foil_kernel
