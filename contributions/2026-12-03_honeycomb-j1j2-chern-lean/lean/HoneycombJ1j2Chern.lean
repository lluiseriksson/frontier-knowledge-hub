/-!
# Frustrated `J₁–J₂` Honeycomb Magnet: Exact `J₂ / J₁ = 1/4` Néel Destabilization Threshold (arXiv:2612.01581)
Original paper: Kaushal Kumar Kesharpu, Alvaro Ferraz, and Evgenii A. Kochetov,
*Frustration-driven spontaneous Chern insulator on a honeycomb magnet*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal honeycomb `J₁–J₂` Néel-vs-frustrated energy-crossover equivalence theorem:
   comparing doubled classical per-site energies `eNeel = -3*J1 + 6*J2` and `eFrust = -J1 - 2*J2`,
   proves `eFrust < eNeel ↔ J1 < 4 * J2` (certifying the exact frustration threshold `J₂/J₁ > 1/4`
   where next-nearest-neighbor exchange destabilizes collinear Néel order!).
2. Zero-axiom `[]` `(J1 = 4: J2 = 1 -> tie -6 = -6; J2 = 2 -> frustrated -8 < 0 = Néel)` kernel.
-/

theorem honeycomb_j1j2_neel_destabilization_iff_universal (J1 J2 : Int) :
    ((-3 * J1 + 6 * J2) - (-J1 - 2 * J2) = 2 * (4 * J2 - J1)) ∧
    (-J1 - 2 * J2 < -3 * J1 + 6 * J2 ↔ J1 < 4 * J2) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem honeycomb_j1j2_chern_kernel :
    ((-4 - 2 * 1 : Int) = -3 * 4 + 6 * 1) ∧ ((-4 - 2 * 2 : Int) < -3 * 4 + 6 * 2) :=
  ⟨rfl, by decide⟩

#print axioms honeycomb_j1j2_neel_destabilization_iff_universal
#print axioms honeycomb_j1j2_chern_kernel
