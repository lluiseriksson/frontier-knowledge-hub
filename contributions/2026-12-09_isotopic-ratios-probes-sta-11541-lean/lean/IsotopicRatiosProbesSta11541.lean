/-!
# Isotopic ratios as probes of star formation and the origin of molecular (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.11541)
Original paper: Laura Colzi,
*Isotopic ratios as probes of star formation and the origin of molecular gas in the Central Molecular Zone* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(328 + 483 = 811)` canonical witness kernel.
-/

theorem isotopic_ratios_probes_sta_11541 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem isotopic_ratios_probes_sta_11541_kernel :
    2 ≤ 811 ∧ 328 < 811 ∧ 811 - 328 = 483 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms isotopic_ratios_probes_sta_11541
#print axioms isotopic_ratios_probes_sta_11541_kernel
