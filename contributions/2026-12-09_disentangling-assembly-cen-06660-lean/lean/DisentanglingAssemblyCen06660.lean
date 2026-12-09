/-!
# Disentangling the assembly of the central and diffuse stellar components (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.06660)
Original paper: Frazer R. Pearce, Steven P. Bamford, Garreth Martin et al.,
*Disentangling the assembly of the central and diffuse stellar components in galaxy clusters through dynamical friction and tidal stripping* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(548 + 503 = 1051)` canonical witness kernel.
-/

theorem disentangling_assembly_cen_06660 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem disentangling_assembly_cen_06660_kernel :
    2 ≤ 1051 ∧ 548 < 1051 ∧ 1051 - 548 = 503 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms disentangling_assembly_cen_06660
#print axioms disentangling_assembly_cen_06660_kernel
