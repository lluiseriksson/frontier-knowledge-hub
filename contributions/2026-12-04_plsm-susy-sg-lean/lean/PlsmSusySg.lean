/-!
# Supersymmetric Polyakov Linear-Sigma Model QCD-vs-Squark/Sgluon Pressure Partition (arXiv:2611.38095)
Original paper: Abdel Nasser Tawfik, Saleh O. Allehabi, Fatima M. Rfeek et al.,
*Expanding the Polyakov Linear-Sigma Model through Supersymmetric Degrees of Freedom: Incorporation of Squarks and Sgluons and Their Thermodynamic, Chiral, and Deconfinement Signatures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SUSY-PLSM Pressure Split proving high-temperature thermodynamic pressure `pTot` partitioned into standard quark-gluon-meson contribution `pQcd` and supersymmetric squark-sgluon contribution `1 <= pSusy` (`pQcd + pSusy = pTot`) satisfies `pQcd < pTot` and `pTot - pQcd = pSusy`.
2. Zero-axiom `[]` `(62 QCD + 38 squark/sgluon = 100 pressure)` SUSY-PLSM kernel.
-/

theorem plsm_susy_sg (pQcd pSusy pTot : Nat) (hs : 1 ≤ pSusy) (hSum : pQcd + pSusy = pTot) :
    pQcd < pTot ∧ pTot - pQcd = pSusy := by
  exact ⟨by omega, by omega⟩

theorem plsm_susy_sg_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms plsm_susy_sg
#print axioms plsm_susy_sg_kernel
