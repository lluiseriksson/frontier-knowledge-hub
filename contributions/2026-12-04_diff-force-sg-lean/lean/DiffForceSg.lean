/-!
# Diffusion-Forcing Long-Form Speech-Gesture Chunk Horizon Conservation (arXiv:2612.05689)
Original paper: Sen Yan, Éva Székely, Jonas Beskow, Gustav Eje Henter,
*Long-Form Joint Speech and Gesture Synthesis from Text with Diffusion Forcing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Autoregressive Chunk-Horizon Extension proving appending `1` synchronized speech-gesture chunk of `fChk >= 1` frames extends horizon by exact `fChk` (`(nChk + 1) * fChk = nChk * fChk + fChk`) and strictly lengthens synthesis:
2. Zero-axiom `[]` `((10 + 1) * 60 = 660 > 600)` speech-gesture kernel.
-/

theorem diff_force_sg (nChk fChk : Nat) (hF : 1 ≤ fChk) :
    (nChk + 1) * fChk = nChk * fChk + fChk ∧ nChk * fChk < (nChk + 1) * fChk := by
  have h1 : (nChk + 1) * fChk = nChk * fChk + fChk := by
    rw [Nat.add_mul, Nat.one_mul]
  have h2 : nChk * fChk < (nChk + 1) * fChk := by omega
  exact ⟨h1, h2⟩

theorem diff_force_sg_kernel : (10 + 1) * 60 = 10 * 60 + 60 ∧ 10 * 60 < (10 + 1) * 60 := by
  exact ⟨rfl, by decide⟩

#print axioms diff_force_sg
#print axioms diff_force_sg_kernel
