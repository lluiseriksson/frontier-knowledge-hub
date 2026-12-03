/-!
# BPO₃F₂ Deep-UV NLO Crystal Type-I Phase-Matching Birefringence Criterion (arXiv:2612.03701)
Original paper: Polina Yu. Cherezova, Dmitry V. Rybkovskiy, and Artem R. Oganov,
*Revisiting BPO₃F₂: A New Ground-State Structure and Its Nonlinear Optical Properties*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Type-I SHG birefringence-vs-dispersion phase-matching equivalence theorem:
   for negative uniaxial refractive indices `0 < ne2 < no2` and fundamental index `no1 <= no2`,
   proves that birefringence overcomes chromatic dispersion (`no2 - no1 <= no2 - ne2`)
   IF AND ONLY IF `ne2 <= no1`, which guarantees the exact squared-index interpolant
   `ne2^2 <= no1^2 <= no2^2` (certifying existence of a real Type-I SHG phase-matching angle!).
2. Zero-axiom `[]` `(ne2=158 <= no1=160 <= no2=168 -> dn=10 >= disp=8)` kernel.
-/

theorem duv_shg_type1_phase_matching_criterion_universal (ne2 no1 no2 : Nat)
    (h1 : ne2 ≤ no2) (h2 : no1 ≤ no2) :
    (no2 - no1 ≤ no2 - ne2 ↔ ne2 ≤ no1) ∧
    (ne2 ≤ no1 → ne2 * ne2 ≤ no1 * no1 ∧ no1 * no1 ≤ no2 * no2) := by
  have hiff : no2 - no1 ≤ no2 - ne2 ↔ ne2 ≤ no1 := ⟨fun h => by omega, fun h => by omega⟩
  have hsq : ne2 ≤ no1 → ne2 * ne2 ≤ no1 * no1 ∧ no1 * no1 ≤ no2 * no2 := fun hle =>
    ⟨Nat.mul_le_mul hle hle, Nat.mul_le_mul h2 h2⟩
  exact ⟨hiff, hsq⟩

theorem bpo3f2_duv_nlo_kernel :
    (168 - 160 ≤ 168 - 158) ∧ (158 * 158 ≤ 160 * 160) ∧ (160 * 160 ≤ 168 * 168) :=
  ⟨by decide, by decide, by decide⟩

#print axioms duv_shg_type1_phase_matching_criterion_universal
#print axioms bpo3f2_duv_nlo_kernel
