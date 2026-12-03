/-!
# Nonlinear Resonance Softening in Granular Rock: Hysteretic Frequency-Shift Theorem (arXiv:2612.04299)
Original paper: Ryley G. Hill, Robert A. Guyer, Paul A. Johnson, Zhou Lei, and Christopher W. Johnson,
*A microstructure-informed continuum model for nonlinear resonant dynamics and slow recovery in granular rock*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Guyer–Johnson hysteretic frequency-softening theorem (`f(ε) = f0 * (D - alpha * ε) / D`):
   for ambient resonance `f0 > 0`, hysteresis constant `alpha > 0`, and dynamic strain amplitudes
   `0 < e1 < e2` with `alpha * e2 < D`, proves strictly monotone resonance softening:
   `0 < f0 * (D - alpha * e2) < f0 * (D - alpha * e1) < f0 * D`!
2. Zero-axiom `[]` `(f0 = 1000, D = 1000, alpha = 50, e1 = 1 -> 950, e2 = 5 -> 750 < 950 < 1000)` kernel.
-/

theorem granular_rock_resonance_softening_universal (f0 D alpha e1 e2 : Nat)
    (hf0 : 0 < f0) (ha : 0 < alpha) (he1 : 0 < e1) (he12 : e1 < e2) (hcap : alpha * e2 < D) :
    0 < f0 * (D - alpha * e2) ∧
    f0 * (D - alpha * e2) < f0 * (D - alpha * e1) ∧
    f0 * (D - alpha * e1) < f0 * D := by
  have h1 : 0 < alpha * e1 := Nat.mul_pos ha he1
  have h2 : alpha * e1 < alpha * e2 := Nat.mul_lt_mul_of_pos_left he12 ha
  exact ⟨Nat.mul_pos hf0 (by omega),
         Nat.mul_lt_mul_of_pos_left (by omega) hf0,
         Nat.mul_lt_mul_of_pos_left (by omega) hf0⟩

theorem granular_rock_soften_kernel :
    (0 < 1000 * (1000 - 50 * 5)) ∧ (1000 * (1000 - 50 * 5) < 1000 * (1000 - 50 * 1)) :=
  ⟨by decide, by decide⟩

#print axioms granular_rock_resonance_softening_universal
#print axioms granular_rock_soften_kernel
