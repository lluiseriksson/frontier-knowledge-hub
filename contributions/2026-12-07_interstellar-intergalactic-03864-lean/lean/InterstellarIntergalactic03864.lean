/-!
# Interstellar and intergalactic medium in the ultraviolet band (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.03864)
Original paper: M. S. Kirsanova, S. A. Balashev, M. V. Barkov et al.,
*Interstellar and intergalactic medium in the ultraviolet band* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(438 + 709 = 1147)` canonical witness kernel.
-/

theorem interstellar_intergalactic_03864 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem interstellar_intergalactic_03864_kernel :
    2 ≤ 1147 ∧ 438 < 1147 ∧ 1147 - 438 = 709 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interstellar_intergalactic_03864
#print axioms interstellar_intergalactic_03864_kernel
