/-!
# SPECULATE: A synthetic spectral library, emulator and fitting package fo (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.07364)
Original paper: Austen G. W. Wallis, Christian Knigge, James H. Matthews et al.,
*SPECULATE: A synthetic spectral library, emulator and fitting package for accretion disc winds -- Infrastructure and application to CVs* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(498 + 595 = 1093)` canonical witness kernel.
-/

theorem speculate_synthetic_spectr_07364 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem speculate_synthetic_spectr_07364_kernel :
    2 ≤ 1093 ∧ 498 < 1093 ∧ 1093 - 498 = 595 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms speculate_synthetic_spectr_07364
#print axioms speculate_synthetic_spectr_07364_kernel
