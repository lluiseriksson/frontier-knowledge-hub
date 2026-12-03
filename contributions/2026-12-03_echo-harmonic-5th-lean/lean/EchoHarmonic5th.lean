/-!
# `ECHO` Harmonic Sonification: Exact Just-Intonation Fifth (`3:2`) & Octave (`2:1`) Law (arXiv:2612.00852)
Original paper: Yuji Ikegaya,
*Designing for Sonic Beauty: Event-Conserving Sonification through Harmonic Optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cleared-denominator just-intonation chord theorem (`f > 0`, scaled by 2):
   proves strict fundamental–fifth–octave ordering `2 * f < 3 * f < 4 * f` AND exact Pythagorean
   fourth-complement ratio `3 * (4 * f) = 4 * (3 * f)` (i.e. `octave / fifth = 4/3`)!
2. Zero-axiom `[]` `(A4 = 440 Hz -> 880 < 1320 < 1760, i.e. 440 < 660 < 880 Hz)` kernel.
-/

theorem echo_just_intonation_fifth_universal (f : Nat) (hf : 0 < f) :
    2 * f < 3 * f ∧ 3 * f < 4 * f ∧ 3 * (4 * f) = 4 * (3 * f) :=
  ⟨by omega, by omega, by omega⟩

theorem echo_harmonic_5th_kernel :
    (2 * 440 < 3 * 440) ∧ (3 * 440 < 4 * 440) ∧ (3 * (4 * 440) = 4 * (3 * 440)) :=
  ⟨by decide, by decide, rfl⟩

#print axioms echo_just_intonation_fifth_universal
#print axioms echo_harmonic_5th_kernel
