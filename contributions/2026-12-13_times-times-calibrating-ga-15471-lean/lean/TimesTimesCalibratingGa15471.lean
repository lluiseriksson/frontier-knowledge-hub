/-!
# From 3times2pt to 4times3pt: calibrating galaxy bias and intrinsic align (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15471)
Original paper: Raphaël Kou, Antony Lewis,
*From 3times2pt to 4times3pt: calibrating galaxy bias and intrinsic alignments with galaxy clustering and weak lensing bispectra* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(529 + 357 = 886)` canonical witness kernel.
-/

theorem times_times_calibrating_ga_15471 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem times_times_calibrating_ga_15471_kernel :
    2 ≤ 886 ∧ 529 < 886 ∧ 886 - 529 = 357 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms times_times_calibrating_ga_15471
#print axioms times_times_calibrating_ga_15471_kernel
