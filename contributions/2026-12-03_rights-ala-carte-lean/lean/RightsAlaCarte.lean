/-!
# Rights à la Carte: Property-Rights Commitment & Fiscal Revenue Frontier (arXiv:2612.02510)
Original paper: Toke Aidt, Margarita Gatsou, Alastair Langtry, and Timo Wochner,
*Rights a la Carte*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal property-rights investment-incentive & elite-fiscal-ceiling theorem:
   for project return `R`, cost `C` (`0 < C < R`), and tax rate `tau = a / D` (`0 < a <= D`), proves:
   - Participation constraint `D * C <= (D - a) * R` holds IF AND ONLY IF elite revenue `a * R <= D * (R - C)`!
   - Strictly positive revenue `0 < a * R` beats expropriation collapse (`0`) whenever `a > 0` and
     the elite commits to `a * R <= D * (R - C)`!
2. Zero-axiom `[]` `(R=100, C=40, D=5, a=3 -> net return 40 >= 40, elite revenue = 60 > 0)` kernel.
-/

theorem rights_ala_carte_fiscal_commitment_iff_universal (R C D a : Int)
    (hR : 0 < R) (ha : 0 < a) :
    (D * C ≤ (D - a) * R ↔ a * R ≤ D * (R - C)) ∧ 0 < a * R := by
  have h1 : (D - a) * R = D * R - a * R := Int.sub_mul D a R
  have h2 : D * (R - C) = D * R - D * C := Int.mul_sub D R C
  have hpos : 0 < a * R := Int.mul_pos ha hR
  exact ⟨⟨fun h => by omega, fun h => by omega⟩, hpos⟩

theorem rights_ala_carte_kernel :
    ((5 * 40 : Int) ≤ (5 - 3) * 100) ∧ ((3 * 100 : Int) = 5 * (100 - 40)) :=
  ⟨by decide, rfl⟩

#print axioms rights_ala_carte_fiscal_commitment_iff_universal
#print axioms rights_ala_carte_kernel
