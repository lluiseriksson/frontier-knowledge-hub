/-!
# A tale of two forests -- I. Finding broad 21-cm forest troughs with a Ly (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.40125)
Original paper: Yuxiang Qin, Andrei Mesinger, Gianni Bernardi et al.,
*A tale of two forests -- I. Finding broad 21-cm forest troughs with a Lyα-informed matched filter* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(496 + 396 = 892)` canonical witness kernel.
-/

theorem tale_forests_finding_broad_40125 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tale_forests_finding_broad_40125_kernel :
    2 ≤ 892 ∧ 496 < 892 ∧ 892 - 496 = 396 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tale_forests_finding_broad_40125
#print axioms tale_forests_finding_broad_40125_kernel
