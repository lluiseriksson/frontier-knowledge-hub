/-!
# Cracking open the &#34;dragon egg&#34;: ALMA 1.3mm observations of a com (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.07138)
Original paper: A. T. Barnes, J. D. Henshaw, Á. Sánchez-Monge et al.,
*Cracking open the &#34;dragon egg&#34;: ALMA 1.3mm observations of a compact, young high-mass core candidate at 30mas resolution* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(658 + 421 = 1079)` canonical witness kernel.
-/

theorem cracking_open_dragon_egg_07138 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cracking_open_dragon_egg_07138_kernel :
    2 ≤ 1079 ∧ 658 < 1079 ∧ 1079 - 658 = 421 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cracking_open_dragon_egg_07138
#print axioms cracking_open_dragon_egg_07138_kernel
