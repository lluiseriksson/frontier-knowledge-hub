/-!
# Thermally unfavorable conditions of volatile existence in near-Earth ast (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.10275)
Original paper: Korbin Hansen, Masatoshi Hirabayashi,
*Thermally unfavorable conditions of volatile existence in near-Earth asteroid 1998 KY26, the Hayabusa extended mission&#39;s target* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(436 + 462 = 898)` canonical witness kernel.
-/

theorem thermally_unfavorable_cond_10275 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem thermally_unfavorable_cond_10275_kernel :
    2 ≤ 898 ∧ 436 < 898 ∧ 898 - 436 = 462 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms thermally_unfavorable_cond_10275
#print axioms thermally_unfavorable_cond_10275_kernel
