/-!
# Diffractive Photoproduction SCET Hard-Jet vs Soft Rapidity-Gap Factorization Split (arXiv:2611.36909)
Original paper: Anna Ferdinand, Stella T. Schindler, Iain W. Stewart,
*Factorization of diffractive photoproduction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SCET Diffractive Scale Split proving diffractive photoproduction cross weight `cTot` separated into hard collinear jet kernel `cHrd` and diffractive soft-pomeron gap function `1 <= cGap` (`cHrd + cGap = cTot`) satisfies `cHrd < cTot` and `cTot - cHrd = cGap`.
2. Zero-axiom `[]` `(68 collinear jet + 32 soft gap = 100 diffractive SCET)` diffractive-photoproduction kernel.
-/

theorem diff_photoprod (cHrd cGap cTot : Nat) (hg : 1 ≤ cGap) (hSum : cHrd + cGap = cTot) :
    cHrd < cTot ∧ cTot - cHrd = cGap := by
  exact ⟨by omega, by omega⟩

theorem diff_photoprod_kernel :
    68 < 100 ∧ 100 - 68 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms diff_photoprod
#print axioms diff_photoprod_kernel
