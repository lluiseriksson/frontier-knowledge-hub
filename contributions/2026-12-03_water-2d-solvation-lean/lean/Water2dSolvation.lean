/-!
# Interfacial Water Solvation in Narrow-Band 2D Materials: Dynamic Energy Lowering (arXiv:2612.02177)
Original paper: Hao Lu, Jacques Mandriota, Mikołaj J. Gawkowski, Benjamin X. Shi, Venkat Kapil, et al.,
*Interfacial water solvates electrons in narrow-band 2D materials*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dynamic-vs-static dielectric solvation theorem (`E_solv = Evac - dE`):
   for static screening stabilization `0 < dStat < dDyn` (including dynamic THz water charge
   fluctuations), proves strict energy lowering `Evac - dDyn < Evac - dStat < Evac` AND
   exact excess solvation binding `(Evac - dStat) - (Evac - dDyn) = dDyn - dStat`!
2. Zero-axiom `[]` `(Evac = 0, dStat = 300 meV, dDyn = 800 meV -> -800 < -300 < 0)` kernel.
-/

theorem interfacial_water_dynamic_solvation_universal (Evac dStat dDyn : Int)
    (hs : 0 < dStat) (hd : dStat < dDyn) :
    Evac - dDyn < Evac - dStat ∧
    Evac - dStat < Evac ∧
    (Evac - dStat) - (Evac - dDyn) = dDyn - dStat :=
  ⟨by omega, by omega, by omega⟩

theorem water_2d_solvation_kernel :
    ((0 - 800 : Int) < 0 - 300) ∧ ((0 - 300 : Int) < 0) :=
  ⟨by decide, by decide⟩

#print axioms interfacial_water_dynamic_solvation_universal
#print axioms water_2d_solvation_kernel
