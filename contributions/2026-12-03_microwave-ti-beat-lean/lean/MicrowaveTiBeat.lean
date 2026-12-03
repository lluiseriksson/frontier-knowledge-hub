/-!
# Orientation-Selective Microwave Temporal Interference DBS: Sub-Carrier Beat Law (arXiv:2612.01903)
Original paper: Mika Söderström and Mariana Dalarsson,
*Orientation-Selective Microwave Temporal Interference Fields for Noninvasive Deep Brain Stimulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal temporal-interference envelope-beat theorem (`0 < f1 < f2 < 2 * f1`):
   proves positive low-frequency beat `0 < f2 - f1`, strict sub-carrier separation `f2 - f1 < f1 < f2`,
   AND exact carrier-beat reconstruction `f1 + (f2 - f1) = f2`!
2. Zero-axiom `[]` `(f1 = 2000 Hz, f2 = 2020 Hz -> beat = 20 Hz < 2000 Hz)` kernel.
-/

theorem microwave_ti_beat_envelope_universal (f1 f2 : Nat)
    (_hf1 : 0 < f1) (hlt : f1 < f2) (hclose : f2 < 2 * f1) :
    0 < f2 - f1 ∧ f2 - f1 < f1 ∧ f1 + (f2 - f1) = f2 :=
  ⟨by omega, by omega, by omega⟩

theorem microwave_ti_beat_kernel :
    (0 < 2020 - 2000) ∧ (2020 - 2000 < 2000) ∧ (2000 + (2020 - 2000) = 2020) :=
  ⟨by decide, by decide, rfl⟩

#print axioms microwave_ti_beat_envelope_universal
#print axioms microwave_ti_beat_kernel
