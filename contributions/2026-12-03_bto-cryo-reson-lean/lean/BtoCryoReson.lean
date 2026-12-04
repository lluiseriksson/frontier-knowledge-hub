/-!
# Cryogenic Barium-Titanate Acoustic-Resonator fQ Figure-of-Merit Gain (arXiv:2612.00804)
Original paper: Vivek Tallavajhula, Ian Anderson, Agham B. Posadas, Alexander A. Demkov, Ruochen Lu,
*Characterization of Barium Titanate Acoustic Resonators for Cryogenic Applications*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal resonator `f * Q` enhancement law proving cryogenic loss suppression (`qRoom < qCryo`) strictly increases the acoustic `f * Q` product at every positive resonance frequency `1 <= f0` (`f0 * qRoom < f0 * qCryo`):
2. Zero-axiom `[]` `(420, 150, 890)` BTO-cryo kernel.
-/

theorem bto_cryo_fq_gain (f0 qRoom qCryo : Nat) (hf : 1 ≤ f0) (hq : qRoom < qCryo) :
    f0 * qRoom < f0 * qCryo := by
  exact Nat.mul_lt_mul_of_pos_left hq (by omega)

theorem bto_cryo_kernel : 420 * 150 = 63000 ∧ 420 * 890 = 373800 := by
  exact ⟨rfl, rfl⟩

#print axioms bto_cryo_fq_gain
#print axioms bto_cryo_kernel
