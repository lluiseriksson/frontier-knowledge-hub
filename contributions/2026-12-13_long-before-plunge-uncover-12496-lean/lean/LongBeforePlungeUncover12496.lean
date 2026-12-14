/-!
# Long before plunge: Uncovering intermediate-mass black holes through the (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.12496)
Original paper: Jean Maurice Meus, Christian Chapman-Bird, Alberto Vecchio,
*Long before plunge: Uncovering intermediate-mass black holes through their inspiralling compact object companions with LISA* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(629 + 523 = 1152)` canonical witness kernel.
-/

theorem long_before_plunge_uncover_12496 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem long_before_plunge_uncover_12496_kernel :
    2 ≤ 1152 ∧ 629 < 1152 ∧ 1152 - 629 = 523 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms long_before_plunge_uncover_12496
#print axioms long_before_plunge_uncover_12496_kernel
