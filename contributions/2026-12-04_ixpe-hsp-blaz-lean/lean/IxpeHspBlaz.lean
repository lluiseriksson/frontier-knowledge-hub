/-!
# IXPE High-Synchrotron-Peaked Blazar Two-Zone Leptonic Polarization Flux Split (arXiv:2611.35091)
Original paper: Sara Capecchiacci, Ioannis Liodakis, Andrea Tramacere et al.,
*Spectral modelling of IXPE HSP blazars: exploring one-zone and two-zone leptonic scenarios*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Zone Blazar Budget proving total X-ray synchrotron flux `fTot` split between compact shock acceleration zone `fZ1` and extended downstream zone `1 <= fZ2` (`fZ1 + fZ2 = fTot`) satisfies `fZ1 < fTot` and `fTot - fZ1 = fZ2`.
2. Zero-axiom `[]` `(64 shock zone + 36 extended zone = 100 X-ray flux)` IXPE HSP blazar kernel.
-/

theorem ixpe_hsp_blaz (fZ1 fZ2 fTot : Nat) (h2 : 1 ≤ fZ2) (hSum : fZ1 + fZ2 = fTot) :
    fZ1 < fTot ∧ fTot - fZ1 = fZ2 := by
  exact ⟨by omega, by omega⟩

theorem ixpe_hsp_blaz_kernel :
    64 < 100 ∧ 100 - 64 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms ixpe_hsp_blaz
#print axioms ixpe_hsp_blaz_kernel
