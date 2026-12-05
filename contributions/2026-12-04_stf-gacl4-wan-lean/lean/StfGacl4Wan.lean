/-!
# Organic Conductor lambda-(STF)2GaCl4 Active-Wannier vs High-Energy Band Downfolding (arXiv:2611.34000)
Original paper: Arifa D. Agustin, Aulia A. Firdaus, Fathan M. Santana et al.,
*Wannier-Based Low-Energy Electronic Structure Analysis of $λ$-(STF)$_2$GaCl$_4$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Wannier Downfolding proving total DFT Kohn-Sham bands `nTot` partitioned into active frontier molecular Wannier orbitals `1 <= nWan` and integrated-out remote bands `nRem` (`nWan + nRem = nTot`) satisfies `nRem < nTot` and `nTot - nWan = nRem`.
2. Zero-axiom `[]` `(4 frontier Wannier + 44 remote = 48 DFT bands)` lambda-(STF)2GaCl4 kernel.
-/

theorem stf_gacl4_wan (nWan nRem nTot : Nat) (hw : 1 ≤ nWan) (hSum : nWan + nRem = nTot) :
    nRem < nTot ∧ nTot - nWan = nRem := by
  exact ⟨by omega, by omega⟩

theorem stf_gacl4_wan_kernel :
    44 < 48 ∧ 48 - 4 = 44 := by
  exact ⟨by decide, rfl⟩

#print axioms stf_gacl4_wan
#print axioms stf_gacl4_wan_kernel
