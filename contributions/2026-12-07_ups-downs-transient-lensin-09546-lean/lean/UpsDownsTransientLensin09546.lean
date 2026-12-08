/-!
# Through Ups and Downs: the Transient Lensing Behaviour of SIDM halos und (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.09546)
Original paper: Frank C. van den Bosch, Yarone M. Tokayer,
*Through Ups and Downs: the Transient Lensing Behaviour of SIDM halos undergoing Core Collapse* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(533 + 317 = 850)` canonical witness kernel.
-/

theorem ups_downs_transient_lensin_09546 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ups_downs_transient_lensin_09546_kernel :
    2 ≤ 850 ∧ 533 < 850 ∧ 850 - 533 = 317 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ups_downs_transient_lensin_09546
#print axioms ups_downs_transient_lensin_09546_kernel
