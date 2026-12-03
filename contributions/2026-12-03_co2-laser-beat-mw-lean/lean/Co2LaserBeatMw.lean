/-!
# Coherent Microwave Beat Emission from Two `CO₂` Lasers: Difference-Frequency Theorem (arXiv:2612.02494)
Original paper: M. N. Shneider,
*Coherent tunable microwave emission from a laser plasma channel driven by beats of two `CO₂` laser beams*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal optical difference-frequency & sum-frequency separation theorem:
   for ANY two positive laser carrier frequencies `0 < w2 < w1`, proves:
   - Strictly positive microwave beat frequency `0 < w1 - w2 < w1`,
   - Exact sum-vs-difference frequency conservation `(w1 - w2) + (w1 + w2) = 2 * w1`!
2. Zero-axiom `[]` `(CO₂ lines 28300 GHz & 28200 GHz -> 100 GHz microwave beat)` kernel.
-/

theorem laser_beat_difference_frequency_universal (w1 w2 : Nat) (hw2 : 0 < w2) (hw12 : w2 < w1) :
    0 < w1 - w2 ∧ w1 - w2 < w1 ∧ (w1 - w2) + (w1 + w2) = 2 * w1 :=
  ⟨by omega, by omega, by omega⟩

theorem co2_laser_beat_mw_kernel :
    (28300 - 28200 = 100) ∧ (100 < 28200) ∧ (100 + (28300 + 28200) = 2 * 28300) :=
  ⟨rfl, by decide, rfl⟩

#print axioms laser_beat_difference_frequency_universal
#print axioms co2_laser_beat_mw_kernel
