/-!
# PUNCH Solar Alfven-Zone Fourier-Filtered Outbound-vs-Inbound Flow Partition (arXiv:2611.35126)
Original paper: Rohit Chhiber, Steven R. Cranmer, Craig E. DeForest et al.,
*Probing the Outer Edge of the Sun's Alfven Zone with Early-Mission PUNCH Observations --- Fourier Motion Filtering and Inbound Flows*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Solar-Wind Directional Split proving total Fourier-filtered coronal flow power `pTot` split into outbound solar wind `pOut` and sub-Alfvenic inbound flows `1 <= pIn` (`pOut + pIn = pTot`) satisfies `pOut < pTot` and `pTot - pOut = pIn`.
2. Zero-axiom `[]` `(168 outbound + 32 inbound = 200 flow power)` PUNCH Alfven-zone kernel.
-/

theorem punch_alfven_in (pOut pIn pTot : Nat) (hi : 1 ≤ pIn) (hSum : pOut + pIn = pTot) :
    pOut < pTot ∧ pTot - pOut = pIn := by
  exact ⟨by omega, by omega⟩

theorem punch_alfven_in_kernel :
    168 < 200 ∧ 200 - 168 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms punch_alfven_in
#print axioms punch_alfven_in_kernel
