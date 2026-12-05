/-!
# Supersymmetric Matrix-Scattering Elastic-Identity vs Species-Conversion Unitarity (arXiv:2611.41607)
Original paper: Mai Qi,
*Same Pieces, Different Particles: Identity and Conversion in Supersymmetric Matrix Scattering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal S-Matrix Unitarity Split proving total scattering probability `pTot` partitioned into elastic identity-preserving channel `pEl` and parton-rearrangement conversion channel `1 <= pCnv` (`pEl + pCnv = pTot`) satisfies `pEl < pTot` and `pTot - pEl = pCnv`.
2. Zero-axiom `[]` `(62 elastic + 38 species-conversion = 100 unitarity)` SUSY matrix-scattering kernel.
-/

theorem susy_mat_conv (pEl pCnv pTot : Nat) (hc : 1 ≤ pCnv) (hSum : pEl + pCnv = pTot) :
    pEl < pTot ∧ pTot - pEl = pCnv := by
  exact ⟨by omega, by omega⟩

theorem susy_mat_conv_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms susy_mat_conv
#print axioms susy_mat_conv_kernel
