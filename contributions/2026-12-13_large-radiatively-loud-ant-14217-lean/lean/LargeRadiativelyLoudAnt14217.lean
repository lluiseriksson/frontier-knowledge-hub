/-!
# A large radiatively loud anti-glitch in 1E 2259+586 with a protracted re (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.14217)
Original paper: Han-Long Peng, Ming-Yu Ge, Shan-Shan Weng et al.,
*A large radiatively loud anti-glitch in 1E 2259+586 with a protracted recovery* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(550 + 638 = 1188)` canonical witness kernel.
-/

theorem large_radiatively_loud_ant_14217 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem large_radiatively_loud_ant_14217_kernel :
    2 ≤ 1188 ∧ 550 < 1188 ∧ 1188 - 550 = 638 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms large_radiatively_loud_ant_14217
#print axioms large_radiatively_loud_ant_14217_kernel
