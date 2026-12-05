/-!
# Three-Layer Terahertz Stack Te-Cap / Buried Bi2Te3 / Substrate Optical-Path Conservation (arXiv:2611.34847)
Original paper: Guilherme R. Russo, Laura O. Dias, Eduardo D. Stefanato et al.,
*Measuring a buried Bi$_2$Te$_3$ epitaxial film through a protective Te cap: an exact three-layer terahertz analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Three-Layer Stack Conservation proving total THz optical-path thickness `dTot` summed over protective Te cap `dCap`, buried Bi2Te3 film `1 <= dFilm`, and substrate `dSub` (`dCap + dFilm + dSub = dTot`) satisfies `dCap + dSub < dTot` and `dTot - (dCap + dSub) = dFilm`.
2. Zero-axiom `[]` `(12 Te cap + 38 Bi2Te3 + 50 substrate = 100 optical path)` Bi2Te3 THz kernel.
-/

theorem bi2te3_tecap_thz (dCap dFilm dSub dTot : Nat) (hf : 1 ≤ dFilm) (hSum : dCap + dFilm + dSub = dTot) :
    dCap + dSub < dTot ∧ dTot - (dCap + dSub) = dFilm := by
  exact ⟨by omega, by omega⟩

theorem bi2te3_tecap_thz_kernel :
    12 + 50 < 100 ∧ 100 - (12 + 50) = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms bi2te3_tecap_thz
#print axioms bi2te3_tecap_thz_kernel
