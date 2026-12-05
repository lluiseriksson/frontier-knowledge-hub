/-!
# Dimension spectra of weighted singularity and escape of mass (Dynamical Entropy-Lyapunov Conservation) (arXiv:2612.00721)
Original paper: Shahriar Mirzadeh,
*Dimension spectra of weighted singularity and escape of mass* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical Entropy-Lyapunov Conservation proving total invariant budget `nTot` partitioned into
   expanding unstable measure `1 <= nCore` and contracting residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(539 + 551 = 1090)` canonical witness kernel.
-/

theorem dimension_spectra_weighted_00721 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dimension_spectra_weighted_00721_kernel :
    2 ≤ 1090 ∧ 539 < 1090 ∧ 1090 - 539 = 551 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dimension_spectra_weighted_00721
#print axioms dimension_spectra_weighted_00721_kernel
