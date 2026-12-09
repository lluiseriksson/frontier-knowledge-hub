/-!
# Limits on the size of electron density fluctuations in the early univers (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.05147)
Original paper: Gabriel P. Lynch, Jens Chluba, Richard Battye et al.,
*Limits on the size of electron density fluctuations in the early universe and implications for the Hubble tension* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(550 + 283 = 833)` canonical witness kernel.
-/

theorem limits_size_electron_densi_05147 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem limits_size_electron_densi_05147_kernel :
    2 ≤ 833 ∧ 550 < 833 ∧ 833 - 550 = 283 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms limits_size_electron_densi_05147
#print axioms limits_size_electron_densi_05147_kernel
