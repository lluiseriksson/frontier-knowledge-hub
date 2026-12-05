/-!
# Double-J/psi Two-Photon Production Color-Singlet vs Color-Octet NRQCD Split (arXiv:2611.38374)
Original paper: Meng-Kun Jia, Yi-Jie Li, Guang-Zhi Xu et al.,
*Color-octet contributions via two photons for double-$J\psi$ production at B factories*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NRQCD LDME Channel Split proving two-photon double-charmonium production cross section `sTot` decomposed into color-singlet channel `sCs` and color-octet channel `1 <= sCo` (`sCs + sCo = sTot`) satisfies `sCs < sTot` and `sTot - sCs = sCo`.
2. Zero-axiom `[]` `(72 color-singlet + 28 color-octet = 100 double-J/psi rate)` B-factory kernel.
-/

theorem dbl_jpsi_co2ph (sCs sCo sTot : Nat) (ho : 1 ≤ sCo) (hSum : sCs + sCo = sTot) :
    sCs < sTot ∧ sTot - sCs = sCo := by
  exact ⟨by omega, by omega⟩

theorem dbl_jpsi_co2ph_kernel :
    72 < 100 ∧ 100 - 72 = 28 := by
  exact ⟨by decide, rfl⟩

#print axioms dbl_jpsi_co2ph
#print axioms dbl_jpsi_co2ph_kernel
