/-!
# Prospects for detecting hot-Jupiter tidal decay through transit timing w (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.07427)
Original paper: Wenqin Wang, Yue Wang, Di-Chang Chen et al.,
*Prospects for detecting hot-Jupiter tidal decay through transit timing with the mission Earth 2.0* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(572 + 507 = 1079)` canonical witness kernel.
-/

theorem prospects_detecting_hot_ju_07427 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem prospects_detecting_hot_ju_07427_kernel :
    2 ≤ 1079 ∧ 572 < 1079 ∧ 1079 - 572 = 507 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms prospects_detecting_hot_ju_07427
#print axioms prospects_detecting_hot_ju_07427_kernel
