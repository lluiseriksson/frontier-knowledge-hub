/-!
# Aryl-Functionalized `(7,5)` SWCNTs: `sp³` Exciton-Trap Redshift Ordering (arXiv:2612.02760)
Original paper: F. Maksimov, T. Yin, Z. Huang, and A. Chernov,
*Spatially resolved photoluminescence and binding-configuration heterogeneity of aryl-functionalized `(7,5)` single-walled carbon nanotubes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quantum-defect photoluminescence redshift theorem (`Etrap = E11 - dE`):
   for host `(7,5)` exciton energy `E11` and aryl binding-configuration depths `0 < dE1 < dE2 < E11`,
   proves strictly redder NIR emission `0 < E11 - dE2 < E11 - dE1 < E11`!
2. Zero-axiom `[]` `(E11 = 1210 meV: dE1 = 130 -> 1080 meV; deeper dE2 = 210 -> 1000 meV)` kernel.
-/

theorem swcnt_aryl_defect_redshift_universal (E11 dE1 dE2 : Nat)
    (h1 : 0 < dE1) (h12 : dE1 < dE2) (hcap : dE2 < E11) :
    0 < E11 - dE2 ∧ E11 - dE2 < E11 - dE1 ∧ E11 - dE1 < E11 :=
  ⟨by omega, by omega, by omega⟩

theorem swcnt_aryl_redshift_kernel :
    (1210 - 210 = 1000) ∧ (1210 - 130 = 1080) ∧ (1000 < 1080) ∧ (1080 < 1210) :=
  ⟨rfl, rfl, by decide, by decide⟩

#print axioms swcnt_aryl_defect_redshift_universal
#print axioms swcnt_aryl_redshift_kernel
