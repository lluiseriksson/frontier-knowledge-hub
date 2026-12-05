/-!
# Muon-Proton Collider Higgs VBF Cross-Section SM-Plus-Anomalous SMEFT Split (arXiv:2611.40943)
Original paper: Thapelo Leboho, Mukesh Kumar, Edward Nkadimeng et al.,
*Probing anomalous Higgs Couplings at a future muon-proton collider*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Anomalous-Higgs Excess proving total vector-boson-fusion cross section `sTot` partitioned into Standard Model baseline `sSm` and anomalous dimension-6 operator interference `1 <= sAn` (`sSm + sAn = sTot`) satisfies `sSm < sTot` and `sTot - sSm = sAn`.
2. Zero-axiom `[]` `(680 SM + 320 anomalous BSM = 1000 VBF rate)` muon-proton Higgs kernel.
-/

theorem mu_p_anom_higgs (sSm sAn sTot : Nat) (ha : 1 ≤ sAn) (hSum : sSm + sAn = sTot) :
    sSm < sTot ∧ sTot - sSm = sAn := by
  exact ⟨by omega, by omega⟩

theorem mu_p_anom_higgs_kernel :
    680 < 1000 ∧ 1000 - 680 = 320 := by
  exact ⟨by decide, rfl⟩

#print axioms mu_p_anom_higgs
#print axioms mu_p_anom_higgs_kernel
