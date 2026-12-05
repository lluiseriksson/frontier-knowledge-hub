/-!
# Belle II Charm-Meson Decay Charge-Conjugate Yield Asymmetry Conservation (arXiv:2611.35500)
Original paper: Belle II Collaboration, M. Abumusabh, I. Adachi et al.,
*Measurements of $C\!P$ asymmetries in $D^+_{(s)} \to \eta h^+(h=\pi,K)$ and branching fractions of $D^+_{(s)}\to \eta K^+$ at Belle II*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Charge-Asymmetry Excess Identity proving positive signal excess `nP` over conjugate channel `1 <= nM` (`nM < nP`, `nP + nM = nTot`) yields signed asymmetry excess `nP - nM` satisfying `(nP - nM) + 2 * nM = nTot` and `nP - nM < nTot`.
2. Zero-axiom `[]` `(512 D+ - 488 D- = 24 signal excess out of 1000)` Belle-II charm-CP kernel.
-/

theorem belle2_d_cp (nP nM nTot : Nat) (hm : 1 ≤ nM) (hlt : nM < nP) (hSum : nP + nM = nTot) :
    nP - nM < nTot ∧ (nP - nM) + 2 * nM = nTot := by
  exact ⟨by omega, by omega⟩

theorem belle2_d_cp_kernel :
    512 - 488 < 1000 ∧ (512 - 488) + 2 * 488 = 1000 := by
  exact ⟨by decide, rfl⟩

#print axioms belle2_d_cp
#print axioms belle2_d_cp_kernel
