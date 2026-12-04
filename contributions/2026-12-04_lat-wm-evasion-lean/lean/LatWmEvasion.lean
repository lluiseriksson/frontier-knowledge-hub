/-!
# Latent-Watermark Native-Evasion vs True-Removal Recovery Gap Bound (arXiv:2612.05397)
Original paper: Hon Ming Yam, Chun Pong Lau,
*Native Evasion Is Not Removal: Recovery-Aware Evaluation and Pathway-Restricted Regeneration for Latent Watermarks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Evasion-vs-Removal Separation proving that when `nRec >= 1` seemingly evaded watermarks remain recoverable (`nRec + nRem = nEvad`), genuine watermark removals are strictly fewer than naive detector evasions `nRem < nEvad ∧ nEvad - nRec = nRem`:
2. Zero-axiom `[]` `(nEvad = 80, nRec = 55, nRem = 25)` latent-watermark kernel.
-/

theorem lat_wm_evasion (nEvad nRec nRem : Nat)
    (hPart : nRec + nRem = nEvad) (hRec : 1 ≤ nRec) :
    nRem < nEvad ∧ nEvad - nRec = nRem := by
  exact ⟨by omega, by omega⟩

theorem lat_wm_kernel : 55 + 25 = 80 ∧ 25 < 80 := by
  exact ⟨rfl, by decide⟩

#print axioms lat_wm_evasion
#print axioms lat_wm_kernel
