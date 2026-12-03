/-!
# Gaia DR4 RR Lyrae Pulsation: Ritter Period–Mean-Density Equivalence (arXiv:2612.03525)
Original paper: G. Clementini, A. Garofalo, R. Molinaro, V. Ripepi, S. Leccia, and L. Monti,
*Gaia Data Release 4: Specific processing and validation of all-sky RR Lyrae and Cepheid stars - The RR Lyrae sample*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Ritter pulsation period–density equivalence theorem (`P1² * rho1 = P2² * rho2`):
   for positive squared pulsation periods `P1sq, P2sq > 0` and positive mean stellar densities
   `rho1, rho2 > 0` obeying `P1sq * rho1 = P2sq * rho2`, proves `rho1 < rho2 ↔ P2sq < P1sq`!
2. Zero-axiom `[]` `(rho1 = 1 < rho2 = 4 -> P1² = 16 > 4 = P2², 16*1 = 4*4)` kernel.
-/

theorem ritter_pulsation_period_density_iff_universal (P1sq P2sq rho1 rho2 : Nat)
    (hp1 : 0 < P1sq) (_hp2 : 0 < P2sq) (hr1 : 0 < rho1) (_hr2 : 0 < rho2)
    (hrit : P1sq * rho1 = P2sq * rho2) :
    rho1 < rho2 ↔ P2sq < P1sq := by
  constructor
  · intro hr
    match Nat.decLt P2sq P1sq with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : P1sq * rho1 < P1sq * rho2 := Nat.mul_lt_mul_of_pos_left hr hp1
        have h2 : P1sq * rho2 ≤ P2sq * rho2 := Nat.mul_le_mul_right rho2 (by omega)
        omega
  · intro hp
    match Nat.decLt rho1 rho2 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : P2sq * rho2 ≤ P2sq * rho1 := Nat.mul_le_mul_left P2sq (by omega)
        have h2 : P2sq * rho1 < P1sq * rho1 := Nat.mul_lt_mul_of_pos_right hp hr1
        omega

theorem gaia_rrlyrae_ritter_kernel :
    (16 * 1 = 4 * 4) ∧ (1 < 4) ∧ (4 < 16) :=
  ⟨rfl, by decide, by decide⟩

#print axioms ritter_pulsation_period_density_iff_universal
#print axioms gaia_rrlyrae_ritter_kernel
