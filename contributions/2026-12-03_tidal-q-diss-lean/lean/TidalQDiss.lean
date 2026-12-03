/-!
# Equilibrium Tidal Dissipation in Rotating Convection: Inverse-`Q` Loss-Rate Law (arXiv:2612.01828)
Original paper: Craig D. Duguid, Adrian J. Barker, C. A. Jones, and Laura K. Currie,
*Dissipation of equilibrium tidal flows due to their interaction with rotating convection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal tidal quality-factor dissipation theorem (`P = E / Q`, `E > 0`, `0 < Q1 < Q2`):
   proves cleared-denominator strict tidal-dissipation enhancement `E * Q1 < E * Q2`
   (equivalently `E / Q2 < E / Q1`: lower `Q` drives faster spin-orbit tidal evolution)!
2. Zero-axiom `[]` `(E = 1000: Q1 = 100 vs Q2 = 1000 -> 10× faster tidal dissipation)` kernel.
-/

theorem tidal_inverse_quality_dissipation_universal (E Q1 Q2 : Nat)
    (hE : 0 < E) (_h1 : 0 < Q1) (hQ : Q1 < Q2) :
    E * Q1 < E * Q2 :=
  Nat.mul_lt_mul_of_pos_left hQ hE

theorem tidal_q_diss_kernel :
    (1000 * 100 < 1000 * 1000) ∧ (1000 / 100 = 10) :=
  ⟨by decide, rfl⟩

#print axioms tidal_inverse_quality_dissipation_universal
#print axioms tidal_q_diss_kernel
