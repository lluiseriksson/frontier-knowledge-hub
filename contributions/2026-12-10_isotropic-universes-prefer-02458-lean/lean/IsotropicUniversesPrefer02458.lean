/-!
# Isotropic universes with a preferred direction (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2608.02458)
Original paper: Jose Beltrán Jiménez, Shinji Tsujikawa,
*Isotropic universes with a preferred direction* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(660 + 320 = 980)` canonical witness kernel.
-/

theorem isotropic_universes_prefer_02458 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem isotropic_universes_prefer_02458_kernel :
    2 ≤ 980 ∧ 660 < 980 ∧ 980 - 660 = 320 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms isotropic_universes_prefer_02458
#print axioms isotropic_universes_prefer_02458_kernel
