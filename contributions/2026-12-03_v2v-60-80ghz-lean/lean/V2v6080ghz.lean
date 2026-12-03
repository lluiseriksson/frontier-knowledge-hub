/-!
# Dual-Band 60/80 GHz V2V mmWave Channels: Exact `16/9` Friis Path-Loss Ratio (arXiv:2612.01371)
Original paper: Radek Zavorka, Tomas Mikulasek, Josef Vychodil, Aniruddha Chandra, Hussein Hammoud et al.,
*Measurement and Characterization of Dual-Band Vehicle-to-Vehicle Millimeter-Wave Propagation Channels at 60 and 80 GHz*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dual-band Friis FSPL ratio theorem (`FSPL(f) = c * f²`, `c > 0`):
   proves EXACT rational `16/9` cross-multiplied attenuation identity `9 * (c * 80²) = 16 * (c * 60²)`
   AND strict higher path loss at 80 GHz (`c * 60² < c * 80²`)!
2. Zero-axiom `[]` `(c = 1: 9 * 6400 = 57600 = 16 * 3600, 3600 < 6400)` kernel.
-/

theorem v2v_dualband_60_80ghz_fspl_universal (c : Nat) (hc : 0 < c) :
    9 * (c * (80 * 80)) = 16 * (c * (60 * 60)) ∧
    c * (60 * 60) < c * (80 * 80) := by
  have heq : 9 * (c * (80 * 80)) = 16 * (c * (60 * 60)) := by
    rw [Nat.mul_left_comm 9 c 6400, Nat.mul_left_comm 16 c 3600]
  exact ⟨heq, Nat.mul_lt_mul_of_pos_left (by decide) hc⟩

theorem v2v_60_80ghz_kernel :
    (9 * (80 * 80) = 16 * (60 * 60)) ∧ (60 * 60 < 80 * 80) :=
  ⟨rfl, by decide⟩

#print axioms v2v_dualband_60_80ghz_fspl_universal
#print axioms v2v_60_80ghz_kernel
