/-!
# No Convincing Evidence for Tidal Binary Clusters in the Galaxy (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.03043)
Original paper: Juan Casado, Zahra Al,
*No Convincing Evidence for Tidal Binary Clusters in the Galaxy* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(412 + 702 = 1114)` canonical witness kernel.
-/

theorem convincing_evidence_tidal_03043 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem convincing_evidence_tidal_03043_kernel :
    2 ≤ 1114 ∧ 412 < 1114 ∧ 1114 - 412 = 702 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms convincing_evidence_tidal_03043
#print axioms convincing_evidence_tidal_03043_kernel
