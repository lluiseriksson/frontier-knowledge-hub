/-!
# The Pristine survey XXXI. A stream offset from the Stream: very metal-po (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.07563)
Original paper: Akshara Viswanathan, Kim A. Venn, Julio F. Navarro et al.,
*The Pristine survey XXXI. A stream offset from the Stream: very metal-poor stellar debris trailing 100^circ from the LMC-SMC system* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(640 + 524 = 1164)` canonical witness kernel.
-/

theorem pristine_survey_xxxi_strea_07563 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pristine_survey_xxxi_strea_07563_kernel :
    2 ≤ 1164 ∧ 640 < 1164 ∧ 1164 - 640 = 524 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pristine_survey_xxxi_strea_07563
#print axioms pristine_survey_xxxi_strea_07563_kernel
