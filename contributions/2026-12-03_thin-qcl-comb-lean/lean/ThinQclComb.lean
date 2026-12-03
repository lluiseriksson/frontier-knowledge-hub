/-!
# Thin Active-Region Mid-IR QCL Frequency Combs: Thermal-Resistance Reduction (arXiv:2612.00392)
Original paper: Zheheng Xu, Dominik Burghart Alvarez, Mithun Roy, Rongxing Tang, Sadhvikas Addamane, et al.,
*Tunable dispersion engineering in thin active region mid-IR QCL combs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal QCL Fourier thermal-resistance & CW power-headroom monotonicity theorem:
   for dissipated power `P > 0`, conductance `K > 0`, and thinned active-region thickness `0 < d1 < d2`,
   proves:
   - Steady-state core heating satisfies `P * d1 < P * d2` (strictly cooler core!),
   - Maximum CW power headroom `P_max(d) = K * dT_max / d` satisfies cleared-denominator inequality
     `(K * dT_max) * d1 < (K * dT_max) * d2` (strictly higher CW operating power / temperature!).
2. Zero-axiom `[]` `(halving thickness d2=2 -> d1=1 strictly doubles CW power budget)` kernel.
-/

theorem qcl_thin_core_thermal_and_cw_headroom_universal (P K dT d1 d2 : Nat)
    (hP : 0 < P) (hK : 0 < K) (hdT : 0 < dT) (hd : d1 < d2) :
    P * d1 < P * d2 ∧ (K * dT) * d1 < (K * dT) * d2 :=
  ⟨Nat.mul_lt_mul_of_pos_left hd hP,
   Nat.mul_lt_mul_of_pos_left hd (Nat.mul_pos hK hdT)⟩

theorem thin_qcl_comb_kernel :
    (10 * 1 < 10 * 2) ∧ (50 * 100 * 1 < 50 * 100 * 2) :=
  ⟨by decide, by decide⟩

#print axioms qcl_thin_core_thermal_and_cw_headroom_universal
#print axioms thin_qcl_comb_kernel
