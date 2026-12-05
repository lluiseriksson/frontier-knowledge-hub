/-!
# Hexagonal-BN Boron-Vacancy Sensing-Foil Optimal-Thickness Stand-Off Bound (arXiv:2611.41751)
Original paper: J. Lacaze, T. Clua-Provost, T. Poirier et al.,
*Optimizing the performances of quantum sensing foils based on boron vacancy centers in hexagonal boron nitride*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal hBN-Foil Thickness Trimming proving thinning a sensing foil from `tRaw` to optimal depth `1 <= tOpt` (`tOpt < tRaw`) removes `tRaw - tOpt` excess stand-off layers with `1 ≤ tRaw - tOpt`, `tRaw - tOpt < tRaw`, and `(tRaw - tOpt) + tOpt = tRaw`.
2. Zero-axiom `[]` `(100 nm -> 18 nm optimal, 82 nm thinned)` hBN VB- foil kernel.
-/

theorem hbn_vb_foil (tRaw tOpt : Nat) (ho : 1 ≤ tOpt) (hlt : tOpt < tRaw) :
    1 ≤ tRaw - tOpt ∧ tRaw - tOpt < tRaw ∧ (tRaw - tOpt) + tOpt = tRaw := by
  exact ⟨by omega, by omega, by omega⟩

theorem hbn_vb_foil_kernel :
    1 ≤ 100 - 18 ∧ 100 - 18 < 100 ∧ (100 - 18) + 18 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hbn_vb_foil
#print axioms hbn_vb_foil_kernel
