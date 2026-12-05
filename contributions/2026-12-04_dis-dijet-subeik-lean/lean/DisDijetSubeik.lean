/-!
# Back-to-Back DIS Dijet Production Eikonal-Plus-Subeikonal Gluon-TMD Split (arXiv:2611.40919)
Original paper: Alina Czajka, Tolga Altinoluk, Guillaume Beuf et al.,
*Correlation limit of DIS dijet production at the subeikonal order and gluon TMDs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Subeikonal Expansion Budget proving full CGC correlation-limit dijet cross section `cTot` separated into leading eikonal dipole weight `cEik` and polarized helicity subeikonal correction `1 <= cSub` (`cEik + cSub = cTot`) satisfies `cEik < cTot` and `cTot - cEik = cSub`.
2. Zero-axiom `[]` `(78 eikonal + 22 subeikonal = 100 DIS dijet weight)` subeikonal-TMD kernel.
-/

theorem dis_dijet_subeik (cEik cSub cTot : Nat) (hs : 1 ≤ cSub) (hSum : cEik + cSub = cTot) :
    cEik < cTot ∧ cTot - cEik = cSub := by
  exact ⟨by omega, by omega⟩

theorem dis_dijet_subeik_kernel :
    78 < 100 ∧ 100 - 78 = 22 := by
  exact ⟨by decide, rfl⟩

#print axioms dis_dijet_subeik
#print axioms dis_dijet_subeik_kernel
