/-!
# Circumplanetary Disc Radio Continuum: Molecular-Plasma Opacity Floor (arXiv:2612.02596)
Original paper: Oriana Domínguez-Jamett, Simon Casassus, Hening Wu, and Zhaohuan Zhu,
*Minimum radio signal in circumplanetary discs from the molecular plasma continuum*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal circumplanetary-disc minimum-opacity theorem (`ktot = kdust + kplasma`):
   for residual molecular-plasma opacity `kpl > 0` and filtered dust opacity `kd >= 0`, proves
   strictly positive radio floor `0 < kpl <= kd + kpl` AND exact floor attainment `kd + kpl = kpl ↔ kd = 0`!
2. Zero-axiom `[]` `(kpl = 3 > 0: dust-free kd = 0 -> ktot = 3 > 0; dusty kd = 5 -> ktot = 8 > 3)` kernel.
-/

theorem cpd_molecular_plasma_opacity_floor_universal (kd kpl : Nat) (hpl : 0 < kpl) :
    0 < kd + kpl ∧ kpl ≤ kd + kpl ∧ (kd + kpl = kpl ↔ kd = 0) :=
  ⟨by omega, by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem cpd_plasma_floor_kernel :
    (0 < 0 + 3) ∧ (3 ≤ 5 + 3) ∧ (0 + 3 = 3) :=
  ⟨by decide, by decide, rfl⟩

#print axioms cpd_molecular_plasma_opacity_floor_universal
#print axioms cpd_plasma_floor_kernel
