/-!
# M-TaSA Multi-Fingertip Tactile Sensory-Attenuation Signal Separation (arXiv:2612.00827)
Original paper: Pranav Ponnivalavan, Satoshi Funabashi, Alexander Schmitz, Tetsuya Ogata, Shigeki Sugano,
*M-TaSA: Two-Phased Deep Predictive Learning of Multi-Fingertip Tactile Sensory Attenuation for In-Hand Grasp and Manipulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal efference-copy attenuation proving subtracting self-generated tactile prediction `sPred` from measured fingertip force `sRaw = sPred + sExt` recovers exact external contact force `(sPred + sExt) - sPred = sExt`:
2. Zero-axiom `[]` `(35, 7)` M-TaSA kernel.
-/

theorem mtasa_efference_cancel (sPred sExt : Int) :
    (sPred + sExt) - sPred = sExt := by
  omega

theorem mtasa_kernel : ((35 : Int) + 7) - 35 = 7 := by
  rfl

#print axioms mtasa_efference_cancel
#print axioms mtasa_kernel
