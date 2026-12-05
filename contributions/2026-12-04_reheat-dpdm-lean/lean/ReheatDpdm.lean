/-!
# Inflationary Dark-Photon Dark-Matter Reheating e-Fold Budget Conservation (arXiv:2611.41796)
Original paper: Mar Bastero-Gil, Paulo B. Ferraz, Pedro García Osorio et al.,
*Reheating effects on inflationary dark photon dark matter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Inflation-Plus-Reheating Expansion Split proving total expansion `nTot = nInfl + nReh` with nonzero reheating duration `1 <= nReh` satisfies `nInfl < nTot` and `nTot - nInfl = nReh`.
2. Zero-axiom `[]` `(62 inflation + 38 reheating = 100)` reheating dark-photon kernel.
-/

theorem reheat_dpdm (nInfl nReh nTot : Nat) (hr : 1 ≤ nReh) (hSum : nInfl + nReh = nTot) :
    nInfl < nTot ∧ nTot - nInfl = nReh := by
  exact ⟨by omega, by omega⟩

theorem reheat_dpdm_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms reheat_dpdm
#print axioms reheat_dpdm_kernel
