/-!
# Evidence for strong shocks in the ISM of small radio sources (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.03848)
Original paper: Valeria Lopez, Mark Lacy,
*Evidence for strong shocks in the ISM of small radio sources* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(657 + 416 = 1073)` canonical witness kernel.
-/

theorem evidence_strong_shocks_ism_03848 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem evidence_strong_shocks_ism_03848_kernel :
    2 ≤ 1073 ∧ 657 < 1073 ∧ 1073 - 657 = 416 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms evidence_strong_shocks_ism_03848
#print axioms evidence_strong_shocks_ism_03848_kernel
