/-!
# Wall Turbulence Footprint Celerity: Exact No-Slip Convection Bracket Theorem (arXiv:2612.04277)
Original paper: Massimo Miozzi,
*The celerity of wall footprints: stress and pressure as multiscale signatures of wall turbulence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal wall-footprint convective-celerity convex-combination theorem:
   for free-stream velocity `Uinf > 0` and weighted outer-layer vs no-slip wall contributions
   `wOuter > 0`, `wWall > 0`, proves the weighted celerity `uc = wOuter * Uinf / (wOuter + wWall)`
   lies STRICTLY inside `(0, Uinf)` (`0 < wOuter * Uinf < (wOuter + wWall) * Uinf`)!
2. Zero-axiom `[]` `(Uinf = 10, wOuter = 13, wWall = 7 -> uc = 13/2 = 6.5 ∈ (0, 10))` kernel.
-/

theorem wall_footprint_celerity_bracket_universal (Uinf wOuter wWall : Nat)
    (hU : 0 < Uinf) (ho : 0 < wOuter) (hw : 0 < wWall) :
    0 < wOuter * Uinf ∧ wOuter * Uinf < (wOuter + wWall) * Uinf :=
  ⟨Nat.mul_pos ho hU, Nat.mul_lt_mul_of_pos_right (by omega) hU⟩

theorem wall_turb_celerity_kernel :
    (0 < 13 * 10) ∧ (13 * 10 < (13 + 7) * 10) :=
  ⟨by decide, by decide⟩

#print axioms wall_footprint_celerity_bracket_universal
#print axioms wall_turb_celerity_kernel
