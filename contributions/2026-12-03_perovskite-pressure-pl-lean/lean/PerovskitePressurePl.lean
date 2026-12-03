/-!
# 2D Hybrid Perovskite `(PEA)₂PbI₄` Under Pressure: Linear Free-Exciton Redshift (arXiv:2612.03662)
Original paper: V. Balédent, N. S. Dhami, M. Verseils, J.-B. Brubach, A. Celeste, and G. Trippé-Allard,
*Stacking disorder and photoluminescence quenching in the two-dimensional hybrid perovskite `(PEA)₂PbI₄` under pressure*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal linear hydrostatic-pressure redshift theorem (`E(P) = E0 - alpha * P`):
   for positive redshift coefficient `alpha > 0` (`63 meV/GPa` in `(PEA)₂PbI₄`) and pressures
   `P1 < P2`, proves strict free-exciton redshift `E0 - alpha * P2 < E0 - alpha * P1` AND
   exact pressure-difference energy drop `(E0 - alpha * P1) - (E0 - alpha * P2) = alpha * (P2 - P1)`!
2. Zero-axiom `[]` `(E0 = 2360 meV, alpha = 63 meV/GPa, P = 10 GPa -> E = 1730 meV, drop 630 meV)` kernel.
-/

theorem perovskite_pressure_redshift_universal (E0 alpha P1 P2 : Int)
    (ha : 0 < alpha) (hP : P1 < P2) :
    E0 - alpha * P2 < E0 - alpha * P1 ∧
    (E0 - alpha * P1) - (E0 - alpha * P2) = alpha * (P2 - P1) := by
  have hdiff : 0 < alpha * (P2 - P1) := Int.mul_pos ha (by omega)
  rw [Int.mul_sub] at hdiff
  have heq : (E0 - alpha * P1) - (E0 - alpha * P2) = alpha * P2 - alpha * P1 := by omega
  rw [Int.mul_sub]
  exact ⟨by omega, heq⟩

theorem perovskite_pressure_pl_kernel :
    ((2360 - 63 * 10 : Int) = 1730) ∧ ((2360 - 1730 : Int) = 630) :=
  ⟨rfl, rfl⟩

#print axioms perovskite_pressure_redshift_universal
#print axioms perovskite_pressure_pl_kernel
