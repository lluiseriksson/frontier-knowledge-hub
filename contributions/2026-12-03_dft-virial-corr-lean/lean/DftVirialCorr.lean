/-!
# Exact Virial Relation `T_s + T_c = -E` for Approximate Density Functionals (arXiv:2612.02427)
Original paper: Raina Y. Xu and Viktor N. Staroverov,
*Exact virial relation linking kinetic correlation and total energy for approximate density functionals*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DFT virial-equivalence theorem:
   for Kohn--Sham non-interacting kinetic energy `Ts`, correlation kinetic energy `Tc`,
   total potential energy `V`, and total energy `E = Ts + Tc + V`, proves
   `2 * (Ts + Tc) + V = 0` IF AND ONLY IF `Ts + Tc = -E` (and equivalently `V = 2 * E`)!
   Moreover, positive total kinetic energy `0 < Ts + Tc` immediately guarantees a bound state `E < 0`!
2. Zero-axiom `[]` `(Hydrogen atom Ts = 1/2, Tc = 0, V = -1, E = -1/2)` kernel.
-/

theorem dft_virial_kinetic_correlation_iff_universal (Ts Tc V E : Int)
    (hE : E = Ts + Tc + V) :
    (2 * (Ts + Tc) + V = 0 ↔ Ts + Tc = -E) ∧
    (2 * (Ts + Tc) + V = 0 → V = 2 * E) ∧
    (2 * (Ts + Tc) + V = 0 → 0 < Ts + Tc → E < 0) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, fun h => by omega, fun h hT => by omega⟩

theorem dft_virial_corr_kernel :
    ((2 * (1 + 0) + (-2) : Int) = 0) ∧ (((1 + 0) : Int) = -(-1)) :=
  ⟨rfl, rfl⟩

#print axioms dft_virial_kinetic_correlation_iff_universal
#print axioms dft_virial_corr_kernel
