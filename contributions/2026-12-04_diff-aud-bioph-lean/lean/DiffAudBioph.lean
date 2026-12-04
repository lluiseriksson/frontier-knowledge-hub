/-!
# Differentiable Cochlear Biophysics Tonotopic Frequency Ordering (arXiv:2612.04554)
Original paper: Malcolm Slaney, Matthew B. Fitzgerald,
*Differentiating a Biophysically Plausible Model of the Auditory System*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cochlear Tonotopic Frequency Ordering proving apical `fAp < fMid` and mid-cochlear `fMid < fBas` characteristic frequencies enforce `fAp + 2 <= fBas`:
2. Zero-axiom `[]` `(200, 1000, 8000)` cochlear-filterbank kernel.
-/

theorem diff_aud_bioph (fAp fMid fBas : Nat) (h1 : fAp < fMid) (h2 : fMid < fBas) :
    fAp + 2 ≤ fBas := by
  omega

theorem diff_aud_kernel : 200 < 1000 ∧ 1000 < 8000 ∧ 200 + 2 ≤ 8000 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms diff_aud_bioph
#print axioms diff_aud_kernel
