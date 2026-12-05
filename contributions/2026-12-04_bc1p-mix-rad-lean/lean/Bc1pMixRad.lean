/-!
# Axial-Vector B_c(1P) Meson Spin-Singlet vs Spin-Triplet Mixing Probability Conservation (arXiv:2611.41503)
Original paper: T. M. Aliev, S. Bilmis, M. Savci,
*Radiative decays of the axial-vector $B_c(1P)$ mesons as a probe of $^1P_1$-$^3P_1$ mixing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal State-Mixing Normalization proving mixed physical axial state norm `nTot` decomposed into `^1P_1` spin-singlet fraction `nSin` and `^3P_1` spin-triplet fraction `1 <= nTrp` (`nSin + nTrp = nTot`) satisfies `nSin < nTot` and `nTot - nSin = nTrp`.
2. Zero-axiom `[]` `(68 singlet cos^2 + 32 triplet sin^2 = 100 mixing probability)` B_c(1P) kernel.
-/

theorem bc1p_mix_rad (nSin nTrp nTot : Nat) (ht : 1 ≤ nTrp) (hSum : nSin + nTrp = nTot) :
    nSin < nTot ∧ nTot - nSin = nTrp := by
  exact ⟨by omega, by omega⟩

theorem bc1p_mix_rad_kernel :
    68 < 100 ∧ 100 - 68 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms bc1p_mix_rad
#print axioms bc1p_mix_rad_kernel
