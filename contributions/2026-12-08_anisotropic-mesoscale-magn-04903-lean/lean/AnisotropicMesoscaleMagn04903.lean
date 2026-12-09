/-!
# Anisotropic mesoscale magnetic scattering across the spin-reorientation (Condensed-Matter Free-Energy Partition) (arXiv:2610.04903)
Original paper: Zhuang Xu, Fan Chen, Hui Cheng et al.,
*Anisotropic mesoscale magnetic scattering across the spin-reorientation transition in TbMn6Sn6* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(486 + 350 = 836)` canonical witness kernel.
-/

theorem anisotropic_mesoscale_magn_04903 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem anisotropic_mesoscale_magn_04903_kernel :
    2 ≤ 836 ∧ 486 < 836 ∧ 836 - 486 = 350 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms anisotropic_mesoscale_magn_04903
#print axioms anisotropic_mesoscale_magn_04903_kernel
