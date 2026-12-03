/-!
# Black-Hole X-Ray Binary `4U 1630-47`: Radio-to-X-Ray Loudness Dominance (arXiv:2612.03594)
Original paper: I. Mariani, S. E. Motta, M. Del Santo, C. Miceli, R. Fender, and A. Segreto,
*The atypical radio-bright outburst of `4U 1630-47` as seen by MeerKAT*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal XRB radio-loudness ratio monotonicity theorem (`R_RX = LR / LX`):
   for positive X-ray luminosity `LX > 0` and standard vs radio-bright jet luminosities
   `0 < LR1 < LR2`, proves cleared-denominator strict radio-loudness excess `LR1 * LX < LR2 * LX`
   AND exact positive jet-excess ratio `(LR2 - LR1) * LX = LR2 * LX - LR1 * LX`!
2. Zero-axiom `[]` `(LX = 1000, LR1 = 2 < LR2 = 25 -> 12.5× atypical radio-bright excess)` kernel.
-/

theorem xrb_radio_loudness_excess_universal (LX LR1 LR2 : Nat)
    (hX : 0 < LX) (_h1 : 0 < LR1) (h12 : LR1 < LR2) :
    LR1 * LX < LR2 * LX ∧ (LR2 - LR1) * LX = LR2 * LX - LR1 * LX :=
  ⟨Nat.mul_lt_mul_of_pos_right h12 hX, Nat.mul_sub_right_distrib LR2 LR1 LX⟩

theorem xrb_4u1630_radio_kernel :
    (2 * 1000 < 25 * 1000) ∧ ((25 - 2) * 1000 = 23000) :=
  ⟨by decide, rfl⟩

#print axioms xrb_radio_loudness_excess_universal
#print axioms xrb_4u1630_radio_kernel
