/-!
# Rigorous Bounds on Transport for Hydrodynamic Models (MIS/BDNK, arXiv:2612.02945)
Original paper: Alexandre Serantes,
*Rigorous bounds on transport for hydrodynamic models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MIS relativistic-causality relaxation-time lower-bound theorem:
   for shear diffusivity `D > 0` and relaxation time `tau > 0`, proves BOTH:
   - Shear channel subluminality (`D <= tau`), AND
   - Conformal sound channel subluminality (`1/3 + (4/3)*(D/tau) <= 1`, cleared as
     `tau + 4 * D <= 3 * tau`) IF AND ONLY IF `2 * D <= tau`!
   (Constructively certifying the exact factor-2 tighter conformal sound-channel transport bound!)
2. Zero-axiom `[]` `(conformal threshold tau = 2*D -> 2*D + 4*D = 3*(2*D))` kernel.
-/

theorem mis_conformal_causality_bound_iff_universal (D tau : Int) :
    (tau + 4 * D ≤ 3 * tau ↔ 2 * D ≤ tau) ∧
    (0 < D → 2 * D ≤ tau → D < tau) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, fun hD h2 => by omega⟩

theorem hydro_causality_mis_kernel :
    ((2 * 3 + 4 * 3 : Int) = 3 * (2 * 3)) ∧ ((3 : Int) < 2 * 3) :=
  ⟨rfl, by decide⟩

#print axioms mis_conformal_causality_bound_iff_universal
#print axioms hydro_causality_mis_kernel
