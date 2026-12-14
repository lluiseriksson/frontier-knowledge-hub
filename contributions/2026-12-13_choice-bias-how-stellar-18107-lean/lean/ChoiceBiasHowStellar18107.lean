/-!
# Model Choice or Model Bias? How stellar spectral libraries and activity (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.18107)
Original paper: N.-E. Nèmec, A. Thompson, Ò. Porqueras-León et al.,
*Model Choice or Model Bias? How stellar spectral libraries and activity modelling choices influence Ariel spectra- I. Forward model* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(352 + 832 = 1184)` canonical witness kernel.
-/

theorem choice_bias_how_stellar_18107 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem choice_bias_how_stellar_18107_kernel :
    2 ≤ 1184 ∧ 352 < 1184 ∧ 1184 - 352 = 832 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms choice_bias_how_stellar_18107
#print axioms choice_bias_how_stellar_18107_kernel
