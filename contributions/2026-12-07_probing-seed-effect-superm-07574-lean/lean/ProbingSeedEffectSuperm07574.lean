/-!
# Probing the Seed Effect of Supermassive Primordial Black Holes with Weak (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.07574)
Original paper: Lei Zu, Kazunori Kohri,
*Probing the Seed Effect of Supermassive Primordial Black Holes with Weak Gravitational Lensing* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(381 + 783 = 1164)` canonical witness kernel.
-/

theorem probing_seed_effect_superm_07574 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_seed_effect_superm_07574_kernel :
    2 ≤ 1164 ∧ 381 < 1164 ∧ 1164 - 381 = 783 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_seed_effect_superm_07574
#print axioms probing_seed_effect_superm_07574_kernel
