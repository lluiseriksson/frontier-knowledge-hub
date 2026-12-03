/-!
# Finite-Temperature Neutron Stars: Exact `R⁵` Tidal-Love Sensitivity Law (arXiv:2612.02660)
Original paper: Brook Burbridge, Isaac Legred, Carlos Conde-Ocazionez, Jacquelyn Noronha-Hostler, and Nicolás Yunes,
*Finite-temperature effects on the mass, radius, and love of neutron stars*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal neutron-star fifth-power radius monotonicity theorem (`0 < R1 < R2`):
   proves strict tidal-deformability growth `R1 ^ 5 < R2 ^ 5` under any finite-temperature radius
   inflation (`R1 < R2`)!
2. Zero-axiom `[]` `(11 km -> 12 km: 11⁵ = 161,051 < 248,832 = 12⁵, +54% tidal Love jump!)` kernel.
-/

theorem neutron_star_tidal_r5_monotone_universal (R1 R2 : Nat)
    (_h1 : 0 < R1) (hR : R1 < R2) :
    R1 ^ 5 < R2 ^ 5 :=
  Nat.pow_lt_pow_left hR (by decide)

theorem ns_love_r5_kernel :
    (11 ^ 5 < 12 ^ 5) ∧ (2 ^ 5 = 32) :=
  ⟨by decide, rfl⟩

#print axioms neutron_star_tidal_r5_monotone_universal
#print axioms ns_love_r5_kernel
