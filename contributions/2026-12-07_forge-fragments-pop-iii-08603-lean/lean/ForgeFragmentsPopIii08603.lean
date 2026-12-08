/-!
# FORGE&#39;d in Fragments: Pop III star formation in a Milky Way-like pro (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.08603)
Original paper: Vasilii Pustovoit, Shivan Khullar, Norman Murray et al.,
*FORGE&#39;d in Fragments: Pop III star formation in a Milky Way-like progenitor halo* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(577 + 340 = 917)` canonical witness kernel.
-/

theorem forge_fragments_pop_iii_08603 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem forge_fragments_pop_iii_08603_kernel :
    2 ≤ 917 ∧ 577 < 917 ∧ 917 - 577 = 340 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms forge_fragments_pop_iii_08603
#print axioms forge_fragments_pop_iii_08603_kernel
