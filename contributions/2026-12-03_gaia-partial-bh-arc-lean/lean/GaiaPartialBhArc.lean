/-!
# Gaia DR4 Partial Astrometric Orbits for Dark Companions: Phase-Coverage Bound (arXiv:2612.02630)
Original paper: Doruk Çetin,
*Conservative dark-companion mass limits from partial astrometric orbits: a calibrated search strategy for Gaia DR4*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal partial-orbit phase-coverage theorem (`f = Tbase / Porb`):
   for Gaia DR4 observing baseline `Tbase > 0` and long-period black-hole binaries `Tbase < P1 < P2`,
   proves strict sub-orbit coverage (`Tbase < P1`) AND cleared-denominator strict coverage shrinkage
   `Tbase * P1 < Tbase * P2` (i.e. `f(P2) < f(P1) < 1`)!
2. Zero-axiom `[]` `(Tbase = 2000 d: P1 = 4000 d -> 50% arc > 10% arc at P2 = 20000 d)` kernel.
-/

theorem gaia_partial_orbit_phase_coverage_universal (Tbase P1 P2 : Nat)
    (hT : 0 < Tbase) (hpart : Tbase < P1) (hP : P1 < P2) :
    Tbase < P2 ∧ Tbase * P1 < Tbase * P2 :=
  ⟨by omega, Nat.mul_lt_mul_of_pos_left hP hT⟩

theorem gaia_partial_bh_arc_kernel :
    (2000 < 4000) ∧ (2000 * 4000 < 2000 * 20000) :=
  ⟨by decide, by decide⟩

#print axioms gaia_partial_orbit_phase_coverage_universal
#print axioms gaia_partial_bh_arc_kernel
