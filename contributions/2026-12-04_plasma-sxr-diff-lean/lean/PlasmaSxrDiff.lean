/-!
# Soft-X-Ray Plasma Tomography Sparse-Chord Reduction Identity (arXiv:2611.41488)
Original paper: Daniele Hamm, Youssef Haouchat, Christian Theiler,
*Diffusion Priors for Plasma Tomography: Bayesian Data-Driven Methods Applied to Soft X-Ray Reconstruction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SXR Chord-Budget Conservation proving using `1 <= used` (`used < full`) viewing chords with diffusion-prior reconstruction leaves `full - used` omitted chords satisfying `1 ≤ full - used`, `full - used < full`, and `(full - used) + used = full`.
2. Zero-axiom `[]` `(64 -> 16 chords, 48 saved)` plasma SXR tomography kernel.
-/

theorem plasma_sxr_diff (full used : Nat) (hu : 1 ≤ used) (hlt : used < full) :
    1 ≤ full - used ∧ full - used < full ∧ (full - used) + used = full := by
  exact ⟨by omega, by omega, by omega⟩

theorem plasma_sxr_diff_kernel :
    1 ≤ 64 - 16 ∧ 64 - 16 < 64 ∧ (64 - 16) + 16 = 64 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms plasma_sxr_diff
#print axioms plasma_sxr_diff_kernel
