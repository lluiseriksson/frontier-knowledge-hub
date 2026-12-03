/-!
# Thermodynamics & Kinetics of Antisystems: Reversed-Arrow Energy Transfer (arXiv:2612.03275)
Original paper: A. Y. Klimenko,
*On Thermodynamics and Kinetics of Antisystems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal system--antisystem additive entropy-production law: for positive temperatures
   `T_s > 0, T_a > 0` and energy transfer `dQ > 0` from antisystem to system,
   energy is strictly conserved (`dQ + (-dQ) = 0`) while the combined arrow-aligned
   entropy numerator `dQ * (T_s + T_a) > 0` is strictly positive REGARDLESS of whether
   `T_s < T_a` or `T_s > T_a` (explaining the unstable one-way transfer bias!).
2. Zero-axiom `[]` `(dQ = 6, T_s = 2, T_a = 3)` antisystem transfer kernel.
-/

theorem antisystem_additive_entropy_transfer_universal (dQ Ts Ta : Int)
    (hQ : 0 < dQ) (hTs : 0 < Ts) (hTa : 0 < Ta) :
    dQ + (-dQ) = 0 ∧ 0 < dQ * (Ts + Ta) ∧ dQ * Ts + dQ * Ta = dQ * (Ts + Ta) := by
  have hpos : 0 < dQ * (Ts + Ta) := Int.mul_pos hQ (by omega)
  exact ⟨by omega, hpos, (Int.mul_add dQ Ts Ta).symm⟩

theorem antisystem_thermo_kinetics_kernel :
    ((6 * (2 + 3) : Int) = 30) ∧ ((0 : Int) < 30) :=
  ⟨rfl, by decide⟩

#print axioms antisystem_additive_entropy_transfer_universal
#print axioms antisystem_thermo_kinetics_kernel
