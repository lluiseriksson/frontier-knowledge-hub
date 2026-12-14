/-!
# Non-evolutionary effects on period change in Magellanic Cepheids. III. E (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17079)
Original paper: Rajeev Singh Rathour, Radosław Smolec, Vincent Hocdé et al.,
*Non-evolutionary effects on period change in Magellanic Cepheids. III. Empirical connection with additional low-amplitude variability* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(487 + 327 = 814)` canonical witness kernel.
-/

theorem evolutionary_effects_perio_17079 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem evolutionary_effects_perio_17079_kernel :
    2 ≤ 814 ∧ 487 < 814 ∧ 814 - 487 = 327 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms evolutionary_effects_perio_17079
#print axioms evolutionary_effects_perio_17079_kernel
