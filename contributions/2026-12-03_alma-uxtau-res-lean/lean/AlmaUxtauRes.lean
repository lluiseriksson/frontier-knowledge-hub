/-!
# ALMA Band-6 Imaging of `UX Tau A` Cavity: Physical Resolution Scaling (arXiv:2612.02320)
Original paper: Marie M. Rodríguez S., Laura M. Pérez, Myriam Benisty, Sean M. Andrews, Jaehan Bae, and John M. Carpenter,
*A Compact Continuum Source Inside the `UX Tau A` Cavity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal interferometric physical-resolution theorem (`R_au = θ * d`):
   for positive disk distance `d > 0` and sharper angular beam `0 < th2 < th1`, proves strictly
   finer physical spatial resolution `0 < th2 * d < th1 * d`!
2. Zero-axiom `[]` `(UX Tau A d = 142 pc: 70 mas -> 9.94 au < 19.88 au at 140 mas)` kernel.
-/

theorem alma_interferometric_linear_resolution_universal (d th1 th2 : Nat)
    (hd : 0 < d) (h2 : 0 < th2) (hbeam : th2 < th1) :
    0 < th2 * d ∧ th2 * d < th1 * d :=
  ⟨Nat.mul_pos h2 hd, Nat.mul_lt_mul_of_pos_right hbeam hd⟩

theorem alma_uxtau_res_kernel :
    (70 * 142 = 9940) ∧ (70 * 142 < 140 * 142) :=
  ⟨rfl, by decide⟩

#print axioms alma_interferometric_linear_resolution_universal
#print axioms alma_uxtau_res_kernel
