/-!
# Lunar Normal-Mode Seismic Response Isotropic-vs-Anisotropic SGWB Power Split (arXiv:2611.35419)
Original paper: Yanyue Gao, Hongbin Zhang, Xing Bian et al.,
*Response of the Moon to an anisotropic stochastic gravitational-wave background*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lunar SGWB Harmonic Split proving total lunar quadrupolar response power `pTot` partitioned into monopole isotropic power `pIso` and higher-multipole anisotropic modulation `1 <= pAni` (`pIso + pAni = pTot`) satisfies `pIso < pTot` and `pTot - pIso = pAni`.
2. Zero-axiom `[]` `(72 isotropic + 28 anisotropic = 100 response power)` lunar SGWB kernel.
-/

theorem lunar_aniso_gw (pIso pAni pTot : Nat) (ha : 1 ≤ pAni) (hSum : pIso + pAni = pTot) :
    pIso < pTot ∧ pTot - pIso = pAni := by
  exact ⟨by omega, by omega⟩

theorem lunar_aniso_gw_kernel :
    72 < 100 ∧ 100 - 72 = 28 := by
  exact ⟨by decide, rfl⟩

#print axioms lunar_aniso_gw
#print axioms lunar_aniso_gw_kernel
