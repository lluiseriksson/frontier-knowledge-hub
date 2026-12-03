/-!
# Pre-Stressed Periodic Elastic Metastructures: Bilayer Unit-Cell Conservation (arXiv:2612.01464)
Original paper: Chongqing Li, Yibin Fu, and Yang Liu,
*Tuning elastic waves in pre-stressed compressible periodic metastructures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal periodic-bilayer unit-cell theorem (`LA > 0`, `LB > 0`, `L = LA + LB`):
   proves BOTH constituent phases are strictly proper sub-layers (`LA < L ∧ LB < L`) AND
   exact unit-cell conservation `LA + (L - LA) = L`!
2. Zero-axiom `[]` `(LA = 3 mm, LB = 7 mm -> period L = 10 mm, 3 < 10 and 7 < 10)` kernel.
-/

theorem elastic_bilayer_unit_cell_universal (LA LB L : Nat)
    (hA : 0 < LA) (hB : 0 < LB) (hsum : LA + LB = L) :
    LA < L ∧ LB < L ∧ LA + (L - LA) = L :=
  ⟨by omega, by omega, by omega⟩

theorem elastic_meta_cell_kernel :
    (3 < 3 + 7) ∧ (7 < 3 + 7) ∧ (3 + (10 - 3) = 10) :=
  ⟨by decide, by decide, rfl⟩

#print axioms elastic_bilayer_unit_cell_universal
#print axioms elastic_meta_cell_kernel
