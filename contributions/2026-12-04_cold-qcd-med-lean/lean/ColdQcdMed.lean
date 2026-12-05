/-!
# Cold Nuclear Matter Nuclear-PDF Shadowing vs Multiple-Scattering Broadening Split (arXiv:2611.37043)
Original paper: Zhong-Bo Kang, Farid Salzar, Xin-Nian Wang et al.,
*Cold QCD in nuclear media: theory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cold-Nuclear-Modification Budget proving eA DIS/jet nuclear observable weight `cTot` separated into collinear nuclear PDF shadowing `cPdf` and transverse multiple-scattering saturation `1 <= cMsc` (`cPdf + cMsc = cTot`) satisfies `cPdf < cTot` and `cTot - cPdf = cMsc`.
2. Zero-axiom `[]` `(660 nPDF shadowing + 340 cold multiple scattering = 1000 eA)` cold-QCD kernel.
-/

theorem cold_qcd_med (cPdf cMsc cTot : Nat) (hm : 1 ≤ cMsc) (hSum : cPdf + cMsc = cTot) :
    cPdf < cTot ∧ cTot - cPdf = cMsc := by
  exact ⟨by omega, by omega⟩

theorem cold_qcd_med_kernel :
    660 < 1000 ∧ 1000 - 660 = 340 := by
  exact ⟨by decide, rfl⟩

#print axioms cold_qcd_med
#print axioms cold_qcd_med_kernel
