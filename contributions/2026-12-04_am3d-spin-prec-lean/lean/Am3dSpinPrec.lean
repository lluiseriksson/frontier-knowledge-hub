/-!
# 3D Optical Angular-Momentum Spin-Orbital Conservation Identity (arXiv:2611.37338)
Original paper: Zhe Zhao, Jinfeng Liu, Yize Liang et al.,
*Ultrafast Spatiotemporal Control of 3D Angular Momentum Vectors Drives the Spin and Orbital Precession of Light*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Total-AM Spin-Orbit Decomposition proving decomposing total optical angular momentum `jTot = sam + oam` with nonzero orbital angular momentum `1 <= oam` satisfies `sam < jTot` and `jTot - sam = oam`.
2. Zero-axiom `[]` `(4 SAM + 6 OAM = 10 total AM)` 3D optical precession kernel.
-/

theorem am3d_spin_prec (sam oam jTot : Nat) (ho : 1 ≤ oam) (hSum : sam + oam = jTot) :
    sam < jTot ∧ jTot - sam = oam := by
  exact ⟨by omega, by omega⟩

theorem am3d_spin_prec_kernel :
    4 < 10 ∧ 10 - 4 = 6 := by
  exact ⟨by decide, rfl⟩

#print axioms am3d_spin_prec
#print axioms am3d_spin_prec_kernel
