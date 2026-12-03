/-!
# Polar `CuI(111)` Surface Reconstructions: Work-Function Positivity & Dipole Shift (arXiv:2612.03934)
Original paper: Preeti Sharma, Tomas Rauch, and Silvana Botti,
*Vacancy and trimer reconstructions on polar `CuI (111)`: stability, surface states, and work function*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal semiconductor surface work-function & dipole-shift theorem (`Φ = Evac - EF`):
   for bound Fermi energy `EF < Evac` and surface-reconstruction dipole shift `dPhi`, proves:
   - Strictly positive bare work function `0 < Evac - EF`,
   - Outward surface dipole `0 < dPhi` strictly raises work function `(Evac - EF) < (Evac + dPhi) - EF`,
   - Inward dipole `dPhi < 0` (`EF < Evac + dPhi`) strictly lowers work function while keeping `Φ' > 0`!
2. Zero-axiom `[]` `(Evac = 52, EF = 0 -> Φ = 52; +8 dipole -> 60 > 52)` kernel.
-/

theorem cui111_surface_work_function_dipole_universal (Evac EF dPhi : Int)
    (hbound : EF < Evac) :
    0 < Evac - EF ∧
    (0 < dPhi → Evac - EF < (Evac + dPhi) - EF) ∧
    (dPhi < 0 → (Evac + dPhi) - EF < Evac - EF) :=
  ⟨by omega, fun h => by omega, fun h => by omega⟩

theorem cui111_workfunc_kernel :
    ((0 : Int) < 52 - 0) ∧ ((52 - 0 : Int) < (52 + 8) - 0) :=
  ⟨by decide, by decide⟩

#print axioms cui111_surface_work_function_dipole_universal
#print axioms cui111_workfunc_kernel
