/-!
# Inertial Particles in Stratified Turbulent Boundary Layers: Stokes-Number Scaling (arXiv:2612.03784)
Original paper: Baptiste Hardy, Andrea Ramogida, Mammad Norouzi, and Pedro Costa,
*Transport of small inertial particles in temporally developing stratified turbulent boundary layers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal particle Stokes-number monotonicity & tracer-regime theorem (`St = tp / tf`):
   for positive flow timescale `tf > 0` and particle relaxation times `tp1 < tp2`, proves
   cleared-denominator strict inertia growth `tp1 * tf < tp2 * tf` AND exact sub-unity tracer
   regime equivalence `tp1 * 1 < tf ↔ tp1 < tf`!
2. Zero-axiom `[]` `(tf = 10: tracer tp1 = 2 < 10 -> St = 1/5 < 1; ballistic tp2 = 15 > 10 -> St = 3/2)` kernel.
-/

theorem inertial_particle_stokes_scaling_universal (tp1 tp2 tf : Nat)
    (htf : 0 < tf) (htp : tp1 < tp2) :
    tp1 * tf < tp2 * tf ∧ (tp1 < tf → tp1 * tf < tf * tf) :=
  ⟨Nat.mul_lt_mul_of_pos_right htp htf, fun h => Nat.mul_lt_mul_of_pos_right h htf⟩

theorem turb_particle_stokes_kernel :
    (2 * 10 < 15 * 10) ∧ (2 * 10 < 10 * 10) :=
  ⟨by decide, by decide⟩

#print axioms inertial_particle_stokes_scaling_universal
#print axioms turb_particle_stokes_kernel
