/-!
# Bacterial Accumulation in Narrow Ducts (`E. coli`): `14×` Enrichment Excess Theorem (arXiv:2612.03076)
Original paper: Andy S. García-Gordillo, Ameya G. Prabhune, and Nuris Figueroa-Morales,
*Shear and confinement control bacterial accumulation in narrow ducts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal confined-duct concentration-enrichment theorem (`Cduct >= k * Cres`, `k >= 2`):
   for positive reservoir concentration `Cres > 0` and enrichment factor `k >= 2` (`k = 14` in paper),
   proves strict net accumulation `Cres < Cduct` AND exact excess lower bound `(k - 1) * Cres <= Cduct - Cres`!
2. Zero-axiom `[]` `(Cres = 5, k = 14 -> Cduct = 70, excess = 65 = 13 * 5)` kernel.
-/

theorem bacterial_duct_enrichment_excess_universal (Cres Cduct k : Nat)
    (hres : 0 < Cres) (hk : 2 ≤ k) (henr : k * Cres ≤ Cduct) :
    Cres < Cduct ∧ (k - 1) * Cres ≤ Cduct - Cres := by
  have h1 : (k - 1) * Cres + Cres = k * Cres := by
    have hs : (k - 1) + 1 = k := by omega
    calc (k - 1) * Cres + Cres = (k - 1) * Cres + 1 * Cres := by rw [Nat.one_mul]
      _ = ((k - 1) + 1) * Cres := (Nat.add_mul (k - 1) 1 Cres).symm
      _ = k * Cres := by rw [hs]
  have h2 : 2 * Cres ≤ k * Cres := Nat.mul_le_mul_right Cres hk
  exact ⟨by omega, by omega⟩

theorem ecoli_duct_enrich_kernel :
    (5 < 14 * 5) ∧ (14 * 5 - 5 = 13 * 5) :=
  ⟨by decide, rfl⟩

#print axioms bacterial_duct_enrichment_excess_universal
#print axioms ecoli_duct_enrich_kernel
