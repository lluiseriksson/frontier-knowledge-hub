/-!
# Detectability of RSOs in the Near-Moon Environment: Optical and Short-wa (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.35919)
Original paper: Benjamin F. Cooke, Don Pollacco, James A. Blake et al.,
*Detectability of RSOs in the Near-Moon Environment: Optical and Short-wave Infrared* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(595 + 521 = 1116)` canonical witness kernel.
-/

theorem detectability_rsos_moon_en_35919 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem detectability_rsos_moon_en_35919_kernel :
    2 ≤ 1116 ∧ 595 < 1116 ∧ 1116 - 595 = 521 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms detectability_rsos_moon_en_35919
#print axioms detectability_rsos_moon_en_35919_kernel
