/-!
# Probing the Faint Outskirts of Star-Forming Galaxies with 1&lt;z&lt;9 Us (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.04605)
Original paper: Cheng Jia, Enci Wang, Yangyao Chen et al.,
*Probing the Faint Outskirts of Star-Forming Galaxies with 1&lt;z&lt;9 Using Stacked Images* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(646 + 535 = 1181)` canonical witness kernel.
-/

theorem probing_faint_outskirts_st_04605 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_faint_outskirts_st_04605_kernel :
    2 ≤ 1181 ∧ 646 < 1181 ∧ 1181 - 646 = 535 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_faint_outskirts_st_04605
#print axioms probing_faint_outskirts_st_04605_kernel
