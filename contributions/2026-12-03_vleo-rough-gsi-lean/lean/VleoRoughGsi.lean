/-!
# VLEO Gas–Surface Roughness Scattering: Maxwell Accommodation Monotonicity (arXiv:2612.01232)
Original paper: Woonghwi Park and Eunji Jun,
*Surface Roughness Effects on Gas-Surface Scattering in VLEO*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Maxwell accommodation-coefficient drag-interpolation theorem:
   for specular/diffuse drag coefficients `cSpec < cDiff` and roughness-driven accommodation
   fractions `0 <= a1 < a2 <= D`, proves:
   - `D * cSpec <= (D - a1) * cSpec + a1 * cDiff < (D - a2) * cSpec + a2 * cDiff <= D * cDiff`!
2. Zero-axiom `[]` `(cSpec=18, cDiff=24, D=4: a=0->72, a=2->84, a=4->96)` kernel.
-/

theorem vleo_maxwell_accommodation_mono_universal (D a1 a2 cSpec cDiff : Int)
    (ha1 : 0 ≤ a1) (h12 : a1 < a2) (ha2 : a2 ≤ D) (hcd : cSpec < cDiff) :
    D * cSpec ≤ (D - a1) * cSpec + a1 * cDiff ∧
    (D - a1) * cSpec + a1 * cDiff < (D - a2) * cSpec + a2 * cDiff ∧
    (D - a2) * cSpec + a2 * cDiff ≤ D * cDiff := by
  have d1 : ((D - a1) * cSpec + a1 * cDiff) - D * cSpec = a1 * (cDiff - cSpec) := by
    simp only [Int.sub_mul, Int.mul_sub]; omega
  have d2 : ((D - a2) * cSpec + a2 * cDiff) - ((D - a1) * cSpec + a1 * cDiff) =
      (a2 - a1) * (cDiff - cSpec) := by
    simp only [Int.sub_mul, Int.mul_sub]; omega
  have d3 : D * cDiff - ((D - a2) * cSpec + a2 * cDiff) = (D - a2) * (cDiff - cSpec) := by
    simp only [Int.sub_mul, Int.mul_sub]; omega
  have p1 : 0 ≤ a1 * (cDiff - cSpec) := Int.mul_nonneg ha1 (by omega)
  have p2 : 0 < (a2 - a1) * (cDiff - cSpec) := Int.mul_pos (by omega) (by omega)
  have p3 : 0 ≤ (D - a2) * (cDiff - cSpec) := Int.mul_nonneg (by omega) (by omega)
  exact ⟨by omega, by omega, by omega⟩

theorem vleo_rough_gsi_kernel :
    ((4 * 18 : Int) < (4 - 2) * 18 + 2 * 24) ∧ (((4 - 2) * 18 + 2 * 24 : Int) < 4 * 24) :=
  ⟨by decide, by decide⟩

#print axioms vleo_maxwell_accommodation_mono_universal
#print axioms vleo_rough_gsi_kernel
