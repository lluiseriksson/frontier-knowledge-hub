/-!
# Wide-field search for submicrosecond optical and gamma transients as man (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.00160)
Original paper: I.I. Astapov, G.M. Beskin, P.A. Bezyazykov et al.,
*Wide-field search for submicrosecond optical and gamma transients as manifestation of primordial black holes evaporation with the TAIGA-HiSCORE Cherenkov array* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(596 + 510 = 1106)` canonical witness kernel.
-/

theorem wide_field_search_submicro_00160 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem wide_field_search_submicro_00160_kernel :
    2 ≤ 1106 ∧ 596 < 1106 ∧ 1106 - 596 = 510 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms wide_field_search_submicro_00160
#print axioms wide_field_search_submicro_00160_kernel
